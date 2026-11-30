# Codex drafted the Academy SQLite schema, persistence, and parameterized queries.
"""Academy persistence with additive, idempotent Education 2.0 migrations."""

from __future__ import annotations

import copy
import json
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from academy_api.curriculum import LEGACY_ACTIVITIES, LESSONS, PATHS, TRACKS
from academy_api.curriculum.drills import DRILL_BY_ID, DRILLS, TOPICS
from academy_api.curriculum.exams import EXAM_BY_ID, EXAMS

SCHEMA_VERSION = 3


def _now() -> datetime:
    return datetime.now(UTC)


def _iso(value: datetime) -> str:
    return value.isoformat()


class Database:
    def __init__(self, path: Path):
        self.path = path

    @contextmanager
    def connection(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path, timeout=5)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    # ------------------------------------------------------------------
    # Schema and seed
    # ------------------------------------------------------------------
    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connection() as connection:
            self._create_base_tables(connection)
            self._migrate_columns(connection)
            self._create_v2_tables(connection)
            self._assign_legacy_slugs(connection)
            self._seed_tracks(connection)
            self._seed_legacy_activities(connection)
            self._seed_lessons(connection)
            self._seed_paths(connection)
            self._backfill_reviews(connection)
            connection.execute(
                """
                INSERT INTO schema_migrations(version, applied_at) VALUES (?, ?)
                ON CONFLICT(version) DO NOTHING
                """,
                (SCHEMA_VERSION, _iso(_now())),
            )

    @staticmethod
    def _create_base_tables(connection: sqlite3.Connection) -> None:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS tracks (
                slug TEXT PRIMARY KEY,
                position INTEGER NOT NULL UNIQUE,
                title_en TEXT NOT NULL,
                title_es TEXT NOT NULL,
                description_en TEXT NOT NULL,
                description_es TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                track_slug TEXT NOT NULL REFERENCES tracks(slug),
                position INTEGER NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('lesson', 'quiz')),
                title_en TEXT NOT NULL,
                title_es TEXT NOT NULL,
                summary_en TEXT NOT NULL,
                summary_es TEXT NOT NULL,
                prompt_en TEXT NOT NULL,
                prompt_es TEXT NOT NULL,
                options_json TEXT NOT NULL DEFAULT '[]',
                correct_answer TEXT NOT NULL DEFAULT '',
                explanation_en TEXT NOT NULL,
                explanation_es TEXT NOT NULL,
                UNIQUE(track_slug, position)
            );
            CREATE TABLE IF NOT EXISTS progress (
                activity_id INTEGER PRIMARY KEY REFERENCES activities(id),
                completed_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL CHECK(length(title) BETWEEN 1 AND 160),
                due_date TEXT,
                completed INTEGER NOT NULL DEFAULT 0 CHECK(completed IN (0, 1))
            );
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """
        )

    @staticmethod
    def _columns(connection: sqlite3.Connection, table: str) -> set[str]:
        return {row["name"] for row in connection.execute(f"PRAGMA table_info({table})")}

    def _migrate_columns(self, connection: sqlite3.Connection) -> None:
        track_columns = self._columns(connection, "tracks")
        for name, definition in (
            ("mode", "TEXT NOT NULL DEFAULT 'lab'"),
            ("sort_order", "INTEGER NOT NULL DEFAULT 0"),
            ("day", "INTEGER"),
        ):
            if name not in track_columns:
                connection.execute(f"ALTER TABLE tracks ADD COLUMN {name} {definition}")

        activity_columns = self._columns(connection, "activities")
        for name, definition in (
            ("slug", "TEXT"),
            ("content_json", "TEXT NOT NULL DEFAULT '{}'"),
            ("day", "INTEGER"),
            ("estimated_minutes", "INTEGER NOT NULL DEFAULT 10"),
        ):
            if name not in activity_columns:
                connection.execute(f"ALTER TABLE activities ADD COLUMN {name} {definition}")

        connection.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS idx_activities_slug ON activities(slug)"
        )

    @staticmethod
    def _create_v2_tables(connection: sqlite3.Connection) -> None:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS activity_paths (
                activity_id INTEGER NOT NULL REFERENCES activities(id) ON DELETE CASCADE,
                track_slug TEXT NOT NULL REFERENCES tracks(slug) ON DELETE CASCADE,
                position INTEGER NOT NULL,
                PRIMARY KEY(activity_id, track_slug)
            );
            CREATE INDEX IF NOT EXISTS idx_activity_paths_track
                ON activity_paths(track_slug, position);
            CREATE TABLE IF NOT EXISTS review_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                activity_id INTEGER NOT NULL UNIQUE REFERENCES activities(id) ON DELETE CASCADE,
                due_at TEXT NOT NULL,
                interval_days INTEGER NOT NULL DEFAULT 1,
                ease REAL NOT NULL DEFAULT 2.5,
                lapses INTEGER NOT NULL DEFAULT 0,
                last_reviewed_at TEXT,
                created_at TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_review_items_due ON review_items(due_at);
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                activity_id INTEGER NOT NULL REFERENCES activities(id) ON DELETE CASCADE,
                answer TEXT NOT NULL,
                correct INTEGER NOT NULL CHECK(correct IN (0, 1)),
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version INTEGER PRIMARY KEY,
                applied_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS drill_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                drill_id TEXT NOT NULL,
                topic TEXT NOT NULL,
                answer TEXT NOT NULL,
                correct INTEGER NOT NULL CHECK(correct IN (0, 1)),
                elapsed_seconds INTEGER NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_drill_attempts_drill
                ON drill_attempts(drill_id, created_at);
            CREATE TABLE IF NOT EXISTS exam_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                exam_id TEXT NOT NULL,
                started_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                submitted_at TEXT,
                score INTEGER NOT NULL DEFAULT 0,
                max_score INTEGER NOT NULL,
                rubric_json TEXT NOT NULL DEFAULT '{}',
                answers_json TEXT NOT NULL DEFAULT '[]',
                review_json TEXT NOT NULL DEFAULT '[]',
                weak_topics_json TEXT NOT NULL DEFAULT '[]',
                duration_seconds INTEGER,
                timed_out INTEGER NOT NULL DEFAULT 0 CHECK(timed_out IN (0, 1)),
                created_at TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_exam_attempts_exam
                ON exam_attempts(exam_id, created_at);
            """
        )

    @staticmethod
    def _assign_legacy_slugs(connection: sqlite3.Connection) -> None:
        rows = connection.execute(
            "SELECT id, track_slug, position FROM activities WHERE slug IS NULL"
        ).fetchall()
        for row in rows:
            connection.execute(
                "UPDATE activities SET slug = ? WHERE id = ?",
                (f"legacy-{row['track_slug']}-{row['position']}", row["id"]),
            )

    def _seed_tracks(self, connection: sqlite3.Connection) -> None:
        for track in TRACKS:
            connection.execute(
                """
                INSERT INTO tracks(
                    slug, position, title_en, title_es, description_en, description_es,
                    mode, sort_order, day
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(slug) DO UPDATE SET
                    title_en = excluded.title_en,
                    title_es = excluded.title_es,
                    description_en = excluded.description_en,
                    description_es = excluded.description_es,
                    mode = excluded.mode,
                    sort_order = excluded.sort_order,
                    day = excluded.day
                """,
                (
                    track["slug"],
                    track["position"],
                    track["title"]["en"],
                    track["title"]["es"],
                    track["description"]["en"],
                    track["description"]["es"],
                    track["mode"],
                    track["sort_order"],
                    track["day"],
                ),
            )

    def _seed_legacy_activities(self, connection: sqlite3.Connection) -> None:
        for activity in LEGACY_ACTIVITIES:
            exists = connection.execute(
                "SELECT 1 FROM activities WHERE slug = ?", (activity["slug"],)
            ).fetchone()
            if exists is None:
                self._upsert_activity(connection, activity, content={})

    def _seed_lessons(self, connection: sqlite3.Connection) -> None:
        for lesson in LESSONS:
            self._upsert_activity(connection, lesson, content=lesson["content"])

    @staticmethod
    def _upsert_activity(
        connection: sqlite3.Connection, activity: dict[str, Any], content: dict[str, Any]
    ) -> None:
        quiz = content.get("quiz", {}) if content else {}
        options = quiz.get("options", [])
        correct_index = quiz.get("correct_index", 0)
        english_options = [option["en"] for option in options] or activity.get("options", [])
        correct_answer = (
            english_options[correct_index]
            if english_options and 0 <= correct_index < len(english_options)
            else activity.get("correct_answer", "")
        )
        connection.execute(
            """
            INSERT INTO activities(
                slug, track_slug, position, kind, title_en, title_es, summary_en, summary_es,
                prompt_en, prompt_es, options_json, correct_answer, explanation_en,
                explanation_es, content_json, day, estimated_minutes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET
                track_slug = excluded.track_slug,
                position = excluded.position,
                kind = excluded.kind,
                title_en = excluded.title_en,
                title_es = excluded.title_es,
                summary_en = excluded.summary_en,
                summary_es = excluded.summary_es,
                prompt_en = excluded.prompt_en,
                prompt_es = excluded.prompt_es,
                options_json = excluded.options_json,
                correct_answer = excluded.correct_answer,
                explanation_en = excluded.explanation_en,
                explanation_es = excluded.explanation_es,
                content_json = excluded.content_json,
                day = excluded.day,
                estimated_minutes = excluded.estimated_minutes
            """,
            (
                activity["slug"],
                activity["track_slug"],
                activity["position"],
                activity.get("kind", "lesson"),
                activity["title"]["en"] if "title" in activity else activity["title_en"],
                activity["title"]["es"] if "title" in activity else activity["title_es"],
                activity["summary"]["en"] if "summary" in activity else activity["summary_en"],
                activity["summary"]["es"] if "summary" in activity else activity["summary_es"],
                activity["summary"]["en"] if "summary" in activity else activity["prompt_en"],
                activity["summary"]["es"] if "summary" in activity else activity["prompt_es"],
                json.dumps(english_options),
                correct_answer,
                content.get("explanation", {}).get(
                    "en", activity.get("explanation_en", activity.get("summary_en", ""))
                )
                if content
                else activity.get("explanation_en", ""),
                content.get("explanation", {}).get(
                    "es", activity.get("explanation_es", activity.get("summary_es", ""))
                )
                if content
                else activity.get("explanation_es", ""),
                json.dumps(content, ensure_ascii=False),
                activity.get("day"),
                activity.get("estimated_minutes", 10),
            ),
        )

    @staticmethod
    def _seed_paths(connection: sqlite3.Connection) -> None:
        ids = {
            row["slug"]: row["id"]
            for row in connection.execute("SELECT id, slug FROM activities WHERE slug IS NOT NULL")
        }
        for lesson in LESSONS:
            activity_id = ids[lesson["slug"]]
            for position, track_slug in enumerate(PATHS[lesson["slug"]]):
                connection.execute(
                    """
                    INSERT INTO activity_paths(activity_id, track_slug, position)
                    VALUES (?, ?, ?)
                    ON CONFLICT(activity_id, track_slug) DO UPDATE SET position = excluded.position
                    """,
                    (activity_id, track_slug, position),
                )
        for activity in LEGACY_ACTIVITIES:
            connection.execute(
                """
                INSERT INTO activity_paths(activity_id, track_slug, position)
                VALUES (?, ?, ?)
                ON CONFLICT(activity_id, track_slug) DO UPDATE SET position = excluded.position
                """,
                (ids[activity["slug"]], activity["track_slug"], activity["position"]),
            )

    def _backfill_reviews(self, connection: sqlite3.Connection) -> None:
        now = _iso(_now())
        connection.execute(
            """
            INSERT OR IGNORE INTO review_items(activity_id, due_at, created_at)
            SELECT activity_id, ?, ? FROM progress
            """,
            (now, now),
        )

    # ------------------------------------------------------------------
    # Curriculum reads
    # ------------------------------------------------------------------
    def curriculum(self) -> dict[str, list[dict[str, Any]]]:
        with self.connection() as connection:
            tracks = connection.execute(
                "SELECT * FROM tracks ORDER BY sort_order, position"
            ).fetchall()
            rows = connection.execute(
                """
                SELECT ap.track_slug AS path_track, ap.position AS path_position,
                       a.*, CASE WHEN p.activity_id IS NULL THEN 0 ELSE 1 END AS completed
                FROM activity_paths ap
                JOIN activities a ON a.id = ap.activity_id
                LEFT JOIN progress p ON p.activity_id = a.id
                ORDER BY ap.track_slug, ap.position
                """
            ).fetchall()
        by_track: dict[str, list[dict[str, Any]]] = {track["slug"]: [] for track in tracks}
        for row in rows:
            by_track.setdefault(row["path_track"], []).append(self._activity(row))
        return {
            "tracks": [
                {
                    "slug": row["slug"],
                    "mode": row["mode"],
                    "day": row["day"],
                    "title": {"en": row["title_en"], "es": row["title_es"]},
                    "description": {"en": row["description_en"], "es": row["description_es"]},
                    "lesson_count": len(by_track[row["slug"]]),
                    "completed_count": sum(
                        item["completed"] for item in by_track[row["slug"]]
                    ),
                    "activities": by_track[row["slug"]],
                }
                for row in tracks
            ]
        }

    def _activity(self, row: sqlite3.Row) -> dict[str, Any]:
        content = self._public_content(row)
        return {
            "id": row["id"],
            "slug": row["slug"],
            "title": {"en": row["title_en"], "es": row["title_es"]},
            "summary": {"en": row["summary_en"], "es": row["summary_es"]},
            "prompt": {"en": row["prompt_en"], "es": row["prompt_es"]},
            "kind": row["kind"],
            "day": row["day"],
            "estimated_minutes": row["estimated_minutes"],
            "options": json.loads(row["options_json"]),
            "completed": bool(row["completed"]),
            "content": content,
        }

    def _public_content(self, row: sqlite3.Row) -> dict[str, Any]:
        raw = row["content_json"]
        try:
            stored = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            stored = {}
        if not stored:
            stored = self._legacy_content(row)
        public = copy.deepcopy(stored)
        quiz = public.get("quiz")
        if isinstance(quiz, dict):
            quiz.pop("correct_index", None)
        return public

    @staticmethod
    def _legacy_content(row: sqlite3.Row) -> dict[str, Any]:
        options = json.loads(row["options_json"]) if row["options_json"] else []
        correct = row["correct_answer"] or ""
        localized_options = [{"en": option, "es": option} for option in options]
        correct_index = options.index(correct) if correct in options else 0
        return {
            "objectives": {"en": [], "es": []},
            "explanation": {
                "en": row["explanation_en"],
                "es": row["explanation_es"],
            },
            "concepts": [],
            "examples": [],
            "notebook": [],
            "exercises": [],
            "quiz": {
                "question": {"en": row["prompt_en"], "es": row["prompt_es"]},
                "options": localized_options,
                "correct_index": correct_index,
                "feedback": {
                    "en": row["explanation_en"],
                    "es": row["explanation_es"],
                },
            },
            "mistakes": {"en": [], "es": []},
            "tips": {"en": [], "es": []},
            "review": [],
        }

    def lesson_context(self, activity_id: int) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                "SELECT * FROM activities WHERE id = ?", (activity_id,)
            ).fetchone()
        if row is None:
            return None
        return {
            "id": row["id"],
            "slug": row["slug"],
            "title": {"en": row["title_en"], "es": row["title_es"]},
            "summary": {"en": row["summary_en"], "es": row["summary_es"]},
            "content": self._internal_content(row),
        }

    def _internal_content(self, row: sqlite3.Row) -> dict[str, Any]:
        raw = row["content_json"]
        try:
            stored = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            stored = {}
        return stored or self._legacy_content(row)

    def activity_by_slug(self, slug: str) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                """
                SELECT a.*, CASE WHEN p.activity_id IS NULL THEN 0 ELSE 1 END AS completed
                FROM activities a LEFT JOIN progress p ON p.activity_id = a.id
                WHERE a.slug = ?
                """,
                (slug,),
            ).fetchone()
        return self._activity(row) if row else None

    # ------------------------------------------------------------------
    # Progress and review
    # ------------------------------------------------------------------
    def complete_activity(self, activity_id: int) -> bool | None:
        with self.connection() as connection:
            activity = connection.execute(
                "SELECT id FROM activities WHERE id = ?", (activity_id,)
            ).fetchone()
            if activity is None:
                return None
            now = _now()
            connection.execute(
                "INSERT OR IGNORE INTO progress(activity_id, completed_at) VALUES (?, ?)",
                (activity_id, _iso(now)),
            )
            connection.execute(
                """
                INSERT OR IGNORE INTO review_items(activity_id, due_at, interval_days, created_at)
                VALUES (?, ?, 1, ?)
                """,
                (activity_id, _iso(now + timedelta(days=1)), _iso(now)),
            )
        return True

    def submit_answer(self, activity_id: int, answer: str) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                "SELECT * FROM activities WHERE id = ?", (activity_id,)
            ).fetchone()
            if row is None:
                return None
            content = self._internal_content(row)
            quiz = content.get("quiz", {})
            correct_index = int(quiz.get("correct_index", 0))
            options = quiz.get("options", [])
            correct_option = (
                options[correct_index]
                if 0 <= correct_index < len(options)
                else {"en": row["correct_answer"], "es": row["correct_answer"]}
            )
            normalized = answer.strip().casefold()
            correct = normalized in {
                str(correct_option.get("en", "")).strip().casefold(),
                str(correct_option.get("es", "")).strip().casefold(),
            }
            now = _now()
            connection.execute(
                "INSERT INTO quiz_attempts(activity_id, answer, correct, created_at) "
                "VALUES (?, ?, ?, ?)",
                (activity_id, answer, int(correct), _iso(now)),
            )
            if correct:
                connection.execute(
                    "INSERT OR IGNORE INTO progress(activity_id, completed_at) VALUES (?, ?)",
                    (activity_id, _iso(now)),
                )
                self._schedule_review(connection, activity_id, remembered=True, now=now)
            else:
                self._schedule_review(connection, activity_id, remembered=False, now=now)
            completed = connection.execute(
                "SELECT 1 FROM progress WHERE activity_id = ?", (activity_id,)
            ).fetchone() is not None
        feedback = quiz.get("feedback", {})
        return {
            "correct": correct,
            "completed": completed,
            "feedback": {
                "en": feedback.get("correct", {}).get("en", "")
                if correct
                else feedback.get("incorrect", {}).get("en", ""),
                "es": feedback.get("correct", {}).get("es", "")
                if correct
                else feedback.get("incorrect", {}).get("es", ""),
            },
            "explanation": {
                "en": row["explanation_en"],
                "es": row["explanation_es"],
            },
        }

    @staticmethod
    def _schedule_review(
        connection: sqlite3.Connection,
        activity_id: int,
        *,
        remembered: bool,
        now: datetime,
    ) -> None:
        existing = connection.execute(
            "SELECT * FROM review_items WHERE activity_id = ?", (activity_id,)
        ).fetchone()
        if existing is None:
            interval = 2 if remembered else 1
            due = now + timedelta(days=interval) if remembered else now
            connection.execute(
                """
                INSERT INTO review_items(
                    activity_id, due_at, interval_days, ease, lapses, last_reviewed_at, created_at
                ) VALUES (?, ?, ?, 2.5, ?, ?, ?)
                """,
                (
                    activity_id,
                    _iso(due),
                    interval,
                    0 if remembered else 1,
                    _iso(now),
                    _iso(now),
                ),
            )
            return
        if remembered:
            interval = max(2, min(120, round(existing["interval_days"] * existing["ease"])))
            ease = min(3.0, existing["ease"] + 0.1)
            lapses = existing["lapses"]
            due = now + timedelta(days=interval)
        else:
            interval = 1
            ease = max(1.3, existing["ease"] - 0.2)
            lapses = existing["lapses"] + 1
            due = now
        connection.execute(
            """
            UPDATE review_items
            SET due_at = ?, interval_days = ?, ease = ?, lapses = ?, last_reviewed_at = ?
            WHERE activity_id = ?
            """,
            (_iso(due), interval, ease, lapses, _iso(now), activity_id),
        )

    def review_queue(self, limit: int = 5) -> dict[str, Any]:
        now = _iso(_now())
        with self.connection() as connection:
            due = connection.execute(
                """
                SELECT r.*, a.slug, a.title_en, a.title_es
                FROM review_items r JOIN activities a ON a.id = r.activity_id
                WHERE r.due_at <= ? ORDER BY r.due_at LIMIT ?
                """,
                (now, limit),
            ).fetchall()
            upcoming = connection.execute(
                """
                SELECT r.*, a.slug, a.title_en, a.title_es
                FROM review_items r JOIN activities a ON a.id = r.activity_id
                WHERE r.due_at > ? ORDER BY r.due_at LIMIT ?
                """,
                (now, limit),
            ).fetchall()
            total_due = connection.execute(
                "SELECT COUNT(*) FROM review_items WHERE due_at <= ?", (now,)
            ).fetchone()[0]
        return {
            "due": [self._review_item(row) for row in due],
            "upcoming": [self._review_item(row) for row in upcoming],
            "total_due": total_due,
        }

    @staticmethod
    def _review_item(row: sqlite3.Row) -> dict[str, Any]:
        return {
            "activity_id": row["activity_id"],
            "slug": row["slug"],
            "title": {"en": row["title_en"], "es": row["title_es"]},
            "due_at": row["due_at"],
            "interval_days": row["interval_days"],
            "lapses": row["lapses"],
        }

    def review_activity(self, activity_id: int, remembered: bool) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                "SELECT * FROM activities WHERE id = ?", (activity_id,)
            ).fetchone()
            if row is None:
                return None
            self._schedule_review(connection, activity_id, remembered=remembered, now=_now())
            item = connection.execute(
                "SELECT * FROM review_items WHERE activity_id = ?", (activity_id,)
            ).fetchone()
        return {
            "activity_id": activity_id,
            "remembered": remembered,
            "due_at": item["due_at"],
            "interval_days": item["interval_days"],
        }

    def dashboard(self) -> dict[str, int | float]:
        with self.connection() as connection:
            total = connection.execute("SELECT COUNT(*) FROM activities").fetchone()[0]
            completed = connection.execute("SELECT COUNT(*) FROM progress").fetchone()[0]
            active_tasks = connection.execute(
                "SELECT COUNT(*) FROM tasks WHERE completed = 0"
            ).fetchone()[0]
            review_due = connection.execute(
                "SELECT COUNT(*) FROM review_items WHERE due_at <= ?", (_iso(_now()),)
            ).fetchone()[0]
        progress = round((completed / total) * 100) if total else 0
        return {
            "completed_activities": completed,
            "total_activities": total,
            "progress_percent": progress,
            "active_tasks": active_tasks,
            "review_due": review_due,
        }

    # ------------------------------------------------------------------
    # Timed drills
    # ------------------------------------------------------------------
    @staticmethod
    def _public_drill(drill: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": drill["id"],
            "topic": drill["topic"],
            "difficulty": drill["difficulty"],
            "seconds": drill["seconds"],
            "prompt": drill["prompt"],
            "options": drill["options"],
            "lesson_slug": drill["lesson_slug"],
        }

    def list_drills(
        self, topic: str | None = None, limit: int = 8
    ) -> dict[str, Any]:
        selected = [
            drill for drill in DRILLS if topic is None or drill["topic"] == topic
        ][: max(1, min(limit, 40))]
        return {
            "drills": [self._public_drill(drill) for drill in selected],
            "topics": [
                {"id": key, "label": value["label"]} for key, value in TOPICS.items()
            ],
        }

    @staticmethod
    def _answer_matches(answer: str, option: dict[str, str]) -> bool:
        normalized = answer.strip().casefold()
        return normalized in {
            str(option.get("en", "")).strip().casefold(),
            str(option.get("es", "")).strip().casefold(),
        }

    def submit_drill(
        self, drill_id: str, answer: str, elapsed_seconds: int
    ) -> dict[str, Any] | None:
        drill = DRILL_BY_ID.get(drill_id)
        if drill is None:
            return None
        correct_option = drill["options"][drill["correct_index"]]
        correct = self._answer_matches(answer, correct_option)
        now = _now()
        with self.connection() as connection:
            connection.execute(
                """
                INSERT INTO drill_attempts(
                    drill_id, topic, answer, correct, elapsed_seconds, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    drill_id,
                    drill["topic"],
                    answer,
                    int(correct),
                    elapsed_seconds,
                    _iso(now),
                ),
            )
            attempt_count = connection.execute(
                "SELECT COUNT(*) FROM drill_attempts WHERE drill_id = ?", (drill_id,)
            ).fetchone()[0]
        reveal_full = correct or attempt_count >= 3
        return {
            "drill_id": drill_id,
            "correct": correct,
            "attempt_count": attempt_count,
            "hints": [] if correct else drill["hints"][: min(attempt_count, len(drill["hints"]))],
            "explanation": drill["explanation"] if reveal_full else None,
            "correct_option": correct_option if reveal_full else None,
        }

    def drill_summary(self) -> dict[str, Any]:
        with self.connection() as connection:
            rows = connection.execute(
                """
                SELECT topic, COUNT(*) AS attempts, SUM(correct) AS correct
                FROM drill_attempts GROUP BY topic ORDER BY topic
                """
            ).fetchall()
        topics = []
        for row in rows:
            attempts = row["attempts"]
            correct = row["correct"] or 0
            accuracy = round(correct / attempts, 3) if attempts else 0
            label = TOPICS.get(row["topic"], {}).get(
                "label", {"en": row["topic"], "es": row["topic"]}
            )
            topics.append(
                {
                    "topic": row["topic"],
                    "label": label,
                    "attempts": attempts,
                    "correct": correct,
                    "accuracy": accuracy,
                    "lesson_slugs": TOPICS.get(row["topic"], {}).get("lesson_slugs", []),
                }
            )
        weak = [
            item
            for item in topics
            if item["attempts"] >= 2 and item["accuracy"] < 0.7
        ]
        weak.sort(key=lambda item: item["accuracy"])
        return {
            "attempts": sum(item["attempts"] for item in topics),
            "topics": topics,
            "weak_topics": weak,
        }

    # ------------------------------------------------------------------
    # Mock exams
    # ------------------------------------------------------------------
    @staticmethod
    def _exam_summary(exam: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": exam["id"],
            "title": exam["title"],
            "description": exam["description"],
            "duration_minutes": exam["duration_minutes"],
            "pass_score": exam["pass_score"],
            "question_count": len(exam["question_ids"]),
            "sections": exam["sections"],
        }

    def list_exams(self) -> dict[str, Any]:
        return {"exams": [self._exam_summary(exam) for exam in EXAMS]}

    def start_exam(self, exam_id: str) -> dict[str, Any] | None:
        exam = EXAM_BY_ID.get(exam_id)
        if exam is None:
            return None
        now = _now()
        expires = now + timedelta(minutes=exam["duration_minutes"])
        questions = [DRILL_BY_ID[drill_id] for drill_id in exam["question_ids"]]
        with self.connection() as connection:
            cursor = connection.execute(
                """
                INSERT INTO exam_attempts(
                    exam_id, started_at, expires_at, max_score, rubric_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    exam_id,
                    _iso(now),
                    _iso(expires),
                    len(questions),
                    json.dumps({"sections": exam["sections"]}),
                    _iso(now),
                ),
            )
            attempt_id = cursor.lastrowid
        return {
            "attempt_id": attempt_id,
            "exam_id": exam_id,
            "title": exam["title"],
            "description": exam["description"],
            "started_at": _iso(now),
            "expires_at": _iso(expires),
            "duration_minutes": exam["duration_minutes"],
            "pass_score": exam["pass_score"],
            "sections": exam["sections"],
            "questions": [self._public_drill(question) for question in questions],
        }

    def exam_attempt(self, attempt_id: int) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                "SELECT * FROM exam_attempts WHERE id = ?", (attempt_id,)
            ).fetchone()
        if row is None:
            return None
        exam = EXAM_BY_ID.get(
            row["exam_id"],
            {"title": {"en": row["exam_id"], "es": row["exam_id"]}},
        )
        rubric = json.loads(row["rubric_json"])
        return {
            "attempt_id": row["id"],
            "exam_id": row["exam_id"],
            "title": exam["title"],
            "started_at": row["started_at"],
            "expires_at": row["expires_at"],
            "submitted_at": row["submitted_at"],
            "score": row["score"],
            "max_score": row["max_score"],
            "percentage": round((row["score"] / row["max_score"]) * 100) if row["max_score"] else 0,
            "passed": bool(rubric.get("passed", False)),
            "rubric": rubric,
            "answers": json.loads(row["answers_json"]),
            "review": json.loads(row["review_json"]),
            "weak_topics": json.loads(row["weak_topics_json"]),
            "duration_seconds": row["duration_seconds"],
            "timed_out": bool(row["timed_out"]),
        }

    def submit_exam(
        self, attempt_id: int, answers: dict[str, str]
    ) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                "SELECT * FROM exam_attempts WHERE id = ?", (attempt_id,)
            ).fetchone()
            if row is None or row["submitted_at"] is not None:
                return None
            exam = EXAM_BY_ID.get(row["exam_id"])
            if exam is None:
                return None
            questions = [DRILL_BY_ID[drill_id] for drill_id in exam["question_ids"]]
            review = []
            section_stats: dict[str, dict[str, int]] = {}
            wrong_by_topic: dict[str, int] = {}
            score = 0
            for question in questions:
                selected = answers.get(question["id"], "")
                correct_option = question["options"][question["correct_index"]]
                is_correct = self._answer_matches(selected, correct_option)
                if is_correct:
                    score += 1
                else:
                    wrong_by_topic[question["topic"]] = (
                        wrong_by_topic.get(question["topic"], 0) + 1
                    )
                stats = section_stats.setdefault(
                    question["topic"], {"correct": 0, "total": 0}
                )
                stats["total"] += 1
                stats["correct"] += int(is_correct)
                review.append(
                    {
                        "drill_id": question["id"],
                        "topic": question["topic"],
                        "question": question["prompt"],
                        "selected": selected,
                        "correct": is_correct,
                        "correct_option": correct_option,
                        "explanation": question["explanation"],
                        "lesson_slug": question["lesson_slug"],
                    }
                )
            max_score = len(questions)
            passed = (score / max_score) >= exam["pass_score"] if max_score else False
            rubric = {
                "pass_score": exam["pass_score"],
                "passed": passed,
                "sections": [
                    {
                        "topic": section["topic"],
                        "label": section["label"],
                        "correct": section_stats.get(section["topic"], {}).get("correct", 0),
                        "total": section_stats.get(section["topic"], {}).get("total", 0),
                    }
                    for section in exam["sections"]
                ],
            }
            weak_topics = [
                {
                    "topic": topic,
                    "label": TOPICS.get(topic, {}).get("label", {"en": topic, "es": topic}),
                    "wrong": wrong,
                    "lesson_slugs": TOPICS.get(topic, {}).get("lesson_slugs", []),
                }
                for topic, wrong in sorted(
                    wrong_by_topic.items(), key=lambda item: (-item[1], item[0])
                )
            ]
            now = _now()
            timed_out = now > datetime.fromisoformat(row["expires_at"])
            duration = int((now - datetime.fromisoformat(row["started_at"])).total_seconds())
            connection.execute(
                """
                UPDATE exam_attempts
                SET submitted_at = ?, score = ?, rubric_json = ?, answers_json = ?,
                    review_json = ?, weak_topics_json = ?, duration_seconds = ?, timed_out = ?
                WHERE id = ?
                """,
                (
                    _iso(now),
                    score,
                    json.dumps(rubric, ensure_ascii=False),
                    json.dumps(answers, ensure_ascii=False),
                    json.dumps(review, ensure_ascii=False),
                    json.dumps(weak_topics, ensure_ascii=False),
                    duration,
                    int(timed_out),
                    attempt_id,
                ),
            )
        result = self.exam_attempt(attempt_id)
        if result is not None:
            result["passed"] = passed
        return result

    def exam_attempts(self, limit: int = 10) -> dict[str, Any]:
        with self.connection() as connection:
            rows = connection.execute(
                """
                SELECT id, exam_id, started_at, submitted_at, score, max_score
                FROM exam_attempts WHERE submitted_at IS NOT NULL
                ORDER BY id DESC LIMIT ?
                """,
                (max(1, min(limit, 50)),),
            ).fetchall()
        attempts = []
        for row in rows:
            exam = EXAM_BY_ID.get(row["exam_id"], {})
            attempts.append(
                {
                    "attempt_id": row["id"],
                    "exam_id": row["exam_id"],
                    "title": exam.get("title", {"en": row["exam_id"], "es": row["exam_id"]}),
                    "started_at": row["started_at"],
                    "submitted_at": row["submitted_at"],
                    "score": row["score"],
                    "max_score": row["max_score"],
                    "percentage": round((row["score"] / row["max_score"]) * 100)
                    if row["max_score"]
                    else 0,
                }
            )
        return {"attempts": attempts}

    # ------------------------------------------------------------------
    # Tasks and settings
    # ------------------------------------------------------------------
    def list_tasks(self) -> list[dict[str, Any]]:
        with self.connection() as connection:
            rows = connection.execute(
                "SELECT id, title, due_date, completed FROM tasks ORDER BY completed, id DESC"
            ).fetchall()
        return [
            {
                "id": row["id"],
                "title": row["title"],
                "due_date": row["due_date"],
                "completed": bool(row["completed"]),
            }
            for row in rows
        ]

    def create_task(self, title: str, due_date: str | None) -> dict[str, Any]:
        with self.connection() as connection:
            cursor = connection.execute(
                "INSERT INTO tasks(title, due_date) VALUES (?, ?)", (title, due_date)
            )
            task_id = cursor.lastrowid
        return {"id": task_id, "title": title, "due_date": due_date, "completed": False}

    def get_setting(self, key: str) -> str | None:
        with self.connection() as connection:
            row = connection.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
        return row["value"] if row else None

    def set_setting(self, key: str, value: str) -> None:
        with self.connection() as connection:
            connection.execute(
                """
                INSERT INTO settings(key, value) VALUES (?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value
                """,
                (key, value),
            )
