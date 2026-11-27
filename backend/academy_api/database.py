# Codex drafted the Academy SQLite schema, persistence, and parameterized queries.
import json
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from academy_api.content import ACTIVITIES, TRACKS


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

    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connection() as connection:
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
            existing = connection.execute("SELECT COUNT(*) FROM tracks").fetchone()[0]
            if existing == 0:
                connection.executemany(
                    """
                    INSERT INTO tracks(
                        slug, position, title_en, title_es, description_en, description_es
                    ) VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (
                            track["slug"],
                            position,
                            track["title_en"],
                            track["title_es"],
                            track["description_en"],
                            track["description_es"],
                        )
                        for position, track in enumerate(TRACKS)
                    ],
                )
                connection.executemany(
                    """
                    INSERT INTO activities(
                        track_slug, position, kind, title_en, title_es, summary_en,
                        summary_es, prompt_en, prompt_es, options_json, correct_answer,
                        explanation_en, explanation_es
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (
                            activity["track_slug"],
                            activity["position"],
                            activity["kind"],
                            activity["title_en"],
                            activity["title_es"],
                            activity["summary_en"],
                            activity["summary_es"],
                            activity["prompt_en"],
                            activity["prompt_es"],
                            json.dumps(activity["options"]),
                            activity["correct_answer"],
                            activity["explanation_en"],
                            activity["explanation_es"],
                        )
                        for activity in ACTIVITIES
                    ],
                )

    def curriculum(self) -> dict[str, list[dict[str, Any]]]:
        with self.connection() as connection:
            tracks = connection.execute("SELECT * FROM tracks ORDER BY position").fetchall()
            activities = connection.execute(
                """
                SELECT a.*, CASE WHEN p.activity_id IS NULL THEN 0 ELSE 1 END AS completed
                FROM activities a LEFT JOIN progress p ON p.activity_id = a.id
                ORDER BY a.position
                """
            ).fetchall()
        by_track: dict[str, list[dict[str, Any]]] = {track["slug"]: [] for track in tracks}
        for row in activities:
            by_track[row["track_slug"]].append(self._activity(row))
        return {
            "tracks": [
                {
                    "slug": row["slug"],
                    "title": {"en": row["title_en"], "es": row["title_es"]},
                    "description": {
                        "en": row["description_en"],
                        "es": row["description_es"],
                    },
                    "lesson_count": len(by_track[row["slug"]]),
                    "completed_count": sum(
                        item["completed"] for item in by_track[row["slug"]]
                    ),
                    "activities": by_track[row["slug"]],
                }
                for row in tracks
            ]
        }

    @staticmethod
    def _activity(row: sqlite3.Row) -> dict[str, Any]:
        return {
            "id": row["id"],
            "title": {"en": row["title_en"], "es": row["title_es"]},
            "summary": {"en": row["summary_en"], "es": row["summary_es"]},
            "prompt": {"en": row["prompt_en"], "es": row["prompt_es"]},
            "kind": row["kind"],
            "options": json.loads(row["options_json"]),
            "completed": bool(row["completed"]),
        }

    def complete_activity(self, activity_id: int) -> bool | None:
        with self.connection() as connection:
            activity = connection.execute(
                "SELECT id FROM activities WHERE id = ?", (activity_id,)
            ).fetchone()
            if activity is None:
                return None
            connection.execute(
                "INSERT OR IGNORE INTO progress(activity_id, completed_at) VALUES (?, ?)",
                (activity_id, datetime.now(UTC).isoformat()),
            )
        return True

    def submit_answer(self, activity_id: int, answer: str) -> dict[str, Any] | None:
        with self.connection() as connection:
            row = connection.execute(
                """
                SELECT kind, correct_answer, explanation_en, explanation_es
                FROM activities WHERE id = ?
                """,
                (activity_id,),
            ).fetchone()
        if row is None:
            return None
        correct = row["kind"] == "quiz" and answer.strip() == row["correct_answer"]
        if correct:
            self.complete_activity(activity_id)
        return {
            "correct": correct,
            "completed": correct,
            "explanation": {"en": row["explanation_en"], "es": row["explanation_es"]},
        }

    def dashboard(self) -> dict[str, int | float]:
        with self.connection() as connection:
            total = connection.execute("SELECT COUNT(*) FROM activities").fetchone()[0]
            completed = connection.execute("SELECT COUNT(*) FROM progress").fetchone()[0]
            active_tasks = connection.execute(
                "SELECT COUNT(*) FROM tasks WHERE completed = 0"
            ).fetchone()[0]
        progress = round((completed / total) * 100) if total else 0
        return {
            "completed_activities": completed,
            "total_activities": total,
            "progress_percent": progress,
            "active_tasks": active_tasks,
        }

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
