"""Behavior tests for the Education 2.0 curriculum, review, and tutor."""

from __future__ import annotations

import sqlite3
from datetime import UTC, datetime, timedelta
from pathlib import Path

from fastapi.testclient import TestClient
from pytest import MonkeyPatch

from academy_api.database import Database


def _tracks(client: TestClient) -> dict[str, dict]:
    return {track["slug"]: track for track in client.get("/api/curriculum").json()["tracks"]}


def _lesson(client: TestClient, slug: str) -> dict:
    for track in client.get("/api/curriculum").json()["tracks"]:
        for activity in track["activities"]:
            if activity.get("slug") == slug:
                return activity
    raise AssertionError(f"lesson {slug} not found")


def test_curriculum_offers_bootcamp_long_term_and_lab_paths(client: TestClient) -> None:
    tracks = _tracks(client)

    bootcamp = [track for track in tracks.values() if track["mode"] == "bootcamp"]
    long_term = [track for track in tracks.values() if track["mode"] == "track"]
    labs = [track for track in tracks.values() if track["mode"] == "lab"]

    assert len(bootcamp) == 10
    assert [track["day"] for track in bootcamp] == list(range(1, 11))
    assert {
        "foundations",
        "algorithms",
        "systems",
        "data",
        "web",
        "craft",
        "ai-cloud",
        "exam-prep",
    } <= set(tracks)
    assert all(track["activities"] for track in long_term)
    assert {"c", "python", "sql", "javascript"} <= {track["slug"] for track in labs}


def test_day_one_lessons_are_complete_bilingual_lessons(client: TestClient) -> None:
    day_one = _tracks(client)["bootcamp-day-1"]
    slugs = [activity["slug"] for activity in day_one["activities"]]

    assert slugs == [
        "variables-types-operators",
        "logical-thinking-pseudocode-flowcharts",
        "first-programs-c-python",
        "day-1-practice-lab",
    ]
    for activity in day_one["activities"]:
        content = activity["content"]
        assert activity["estimated_minutes"] >= 20
        assert len(content["explanation"]["en"].split()) >= 60
        assert len(content["explanation"]["es"].split()) >= 60
        assert len(content["objectives"]["en"]) >= 3
        assert len(content["concepts"]) >= 3
        assert len(content["examples"]) >= 2
        assert len(content["notebook"]) >= 3
        assert all(chunk["text"]["en"] and chunk["text"]["es"] for chunk in content["notebook"])
        assert len(content["exercises"]) >= 2
        assert all(item["hint"]["en"] and item["hint"]["es"] for item in content["exercises"])
        assert len(content["quiz"]["options"]) >= 3
        assert content["quiz"]["feedback"]["correct"]["en"]
        assert len(content["mistakes"]["en"]) >= 2
        assert len(content["tips"]["es"]) >= 2
        assert len(content["review"]) >= 2


def test_every_canonical_lesson_has_the_full_bilingual_structure(
    client: TestClient,
) -> None:
    seen: dict[str, dict] = {}
    for track in client.get("/api/curriculum").json()["tracks"]:
        for activity in track["activities"]:
            if activity.get("slug") and not activity["slug"].startswith("legacy-"):
                seen[activity["slug"]] = activity
    assert len(seen) == 28
    required = {
        "variables-types-operators",
        "logical-thinking-pseudocode-flowcharts",
        "functions-scope",
        "recursion",
        "control-flow",
        "structures",
        "algorithms-search-sort-big-o",
        "first-programs-c-python",
        "sql-first-queries",
        "pointers-memory",
        "oop",
        "functional-async",
        "databases-joins-indexes-transactions",
        "connectors-drivers-sdk-orm-mcp",
        "rest-graphql-http-json-webhooks",
        "frontend-backend-auth",
        "git-debugging-testing-solid-patterns",
        "linux-networking-security",
        "ai-ml-llms",
        "devops-cloud",
        "capstone-projects",
        "logic-puzzles-truth-tables",
        "debugging-mastery",
        "complexity-search-sort-recursion-drills",
        "algorithm-mock-drills",
        "sql-joins-groupby-having-subqueries",
        "sql-debugging-mock-exam",
    }
    assert required <= set(seen)
    for slug, activity in seen.items():
        content = activity["content"]
        assert content["explanation"]["en"] and content["explanation"]["es"], slug
        assert len(content["concepts"]) >= 3, slug
        assert len(content["examples"]) >= 2, slug
        assert len(content["notebook"]) >= 3, slug
        assert len(content["exercises"]) >= 2, slug
        assert len(content["quiz"]["options"]) >= 3, slug
        assert len(content["mistakes"]["en"]) >= 2, slug
        assert len(content["mistakes"]["es"]) >= 2, slug
        assert len(content["tips"]["en"]) >= 2, slug
        assert len(content["tips"]["es"]) >= 2, slug
        assert len(content["review"]) >= 2, slug


def test_lesson_quiz_does_not_leak_the_correct_answer(client: TestClient) -> None:
    lesson = _lesson(client, "variables-types-operators")

    assert "correct_index" not in lesson["content"]["quiz"]
    assert "correct" not in lesson["content"]["quiz"]["options"][0]


def test_quiz_submission_returns_feedback_and_schedules_adaptive_review(
    client: TestClient,
) -> None:
    lesson = _lesson(client, "variables-types-operators")
    quiz = lesson["content"]["quiz"]

    wrong = client.post(
        f"/api/activities/{lesson['id']}/submit",
        json={"answer": "definitely not the answer"},
    )
    review = client.get("/api/review").json()

    assert wrong.status_code == 200
    assert wrong.json()["correct"] is False
    assert wrong.json()["feedback"]["en"]
    assert any(item["activity_id"] == lesson["id"] for item in review["due"])

    correct = None
    for option in quiz["options"]:
        response = client.post(
            f"/api/activities/{lesson['id']}/submit", json={"answer": option["en"]}
        )
        if response.json()["correct"]:
            correct = response
            break
    assert correct is not None
    assert correct.json()["feedback"]["en"]

    remembered = client.post(f"/api/review/{lesson['id']}", json={"remembered": True})
    assert remembered.status_code == 200
    assert remembered.json()["interval_days"] >= 2


def test_review_backfill_preserves_legacy_progress(tmp_path: Path) -> None:
    path = tmp_path / "legacy.db"
    now = datetime.now(UTC).isoformat()
    with sqlite3.connect(path) as connection:
        connection.executescript(
            """
            CREATE TABLE tracks (
                slug TEXT PRIMARY KEY, position INTEGER NOT NULL UNIQUE,
                title_en TEXT NOT NULL, title_es TEXT NOT NULL,
                description_en TEXT NOT NULL, description_es TEXT NOT NULL
            );
            CREATE TABLE activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                track_slug TEXT NOT NULL REFERENCES tracks(slug),
                position INTEGER NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('lesson', 'quiz')),
                title_en TEXT NOT NULL, title_es TEXT NOT NULL,
                summary_en TEXT NOT NULL, summary_es TEXT NOT NULL,
                prompt_en TEXT NOT NULL, prompt_es TEXT NOT NULL,
                options_json TEXT NOT NULL DEFAULT '[]',
                correct_answer TEXT NOT NULL DEFAULT '',
                explanation_en TEXT NOT NULL, explanation_es TEXT NOT NULL,
                UNIQUE(track_slug, position)
            );
            CREATE TABLE progress (
                activity_id INTEGER PRIMARY KEY REFERENCES activities(id),
                completed_at TEXT NOT NULL
            );
            CREATE TABLE tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL, due_date TEXT,
                completed INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
            """
        )
        connection.execute(
            "INSERT INTO tracks VALUES (?, ?, ?, ?, ?, ?)",
            ("c", 0, "C", "C", "Legacy", "Legado"),
        )
        connection.execute(
            """
            INSERT INTO activities(
                track_slug, position, kind, title_en, title_es, summary_en, summary_es,
                prompt_en, prompt_es, options_json, correct_answer, explanation_en,
                explanation_es
            ) VALUES ('c', 0, 'lesson', 'Old C lesson', 'Vieja lección', 'Old', 'Vieja',
                      'Prompt', 'Indicación', '[]', '', 'Old explanation', 'Vieja explicación')
            """
        )
        connection.execute("INSERT INTO progress VALUES (1, ?)", (now,))

    database = Database(path)
    database.initialize()
    database.initialize()

    curriculum = database.curriculum()
    tracks = {track["slug"]: track for track in curriculum["tracks"]}
    legacy = next(
        activity
        for activity in tracks["c"]["activities"]
        if activity["id"] == 1
    )
    assert legacy["title"]["en"] == "Old C lesson"
    assert legacy["completed"] is True
    assert tracks["c"]["completed_count"] == 1
    assert database.dashboard()["completed_activities"] == 1
    assert database.review_queue()["due"][0]["activity_id"] == 1
    with sqlite3.connect(path) as connection:
        assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        versions = {
            row[0] for row in connection.execute("SELECT version FROM schema_migrations")
        }
        assert versions == {3}
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        assert {"drill_attempts", "exam_attempts", "activity_paths"} <= tables


def test_initialize_is_idempotent_and_keeps_content_stable(tmp_path: Path) -> None:
    database = Database(tmp_path / "stable.db")
    database.initialize()
    first = database.curriculum()
    database.initialize()
    second = database.curriculum()

    first_lessons = {
        activity["slug"]: activity["id"]
        for track in first["tracks"]
        for activity in track["activities"]
        if activity.get("slug")
    }
    second_lessons = {
        activity["slug"]: activity["id"]
        for track in second["tracks"]
        for activity in track["activities"]
        if activity.get("slug")
    }
    assert first_lessons == second_lessons
    assert len(first_lessons) >= 28


def test_tutor_uses_lesson_context_and_labels_guided_fallback(client: TestClient) -> None:
    lesson = _lesson(client, "logical-thinking-pseudocode-flowcharts")
    response = client.post(
        "/api/tutor/messages",
        json={
            "message": "Give me a hint",
            "language": "en",
            "level": "beginner",
            "activity_id": lesson["id"],
            "mode": "hint",
        },
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["provider"] == "local-guided"
    assert "guide" in payload["reply"].lower() or "hint" in payload["reply"].lower()
    assert "language model" not in payload["reply"].lower()


def test_ringo_http_adapter_is_disabled_by_default(
    client: TestClient, monkeypatch: MonkeyPatch
) -> None:
    calls = []

    def adapter(*args, **kwargs):
        calls.append((args, kwargs))
        return "remote reply"

    monkeypatch.setattr("academy_api.tutor.fetch_ringo_reply", adapter)
    response = client.post(
        "/api/tutor/messages",
        json={"message": "Explain variables", "language": "en", "level": "beginner"},
    )

    assert response.status_code == 201
    assert response.json()["provider"] == "local-guided"
    assert calls == []


def test_notebook_reader_accepts_lesson_text_with_origin_guard(
    client: TestClient, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.setattr("academy_api.app.synthesize_reply", lambda text, language: b"RIFF")
    body = {"text": "A variable names a value.", "language": "en"}

    assert client.post("/api/voice/read", json=body).status_code == 403
    response = client.post(
        "/api/voice/read", json=body, headers={"Origin": "http://127.0.0.1:4175"}
    )
    assert response.status_code == 200
    assert response.content == b"RIFF"


def test_review_queue_includes_completed_lessons_due_later(client: TestClient) -> None:
    lesson = _lesson(client, "first-programs-c-python")
    client.post(f"/api/activities/{lesson['id']}/complete")

    queue = client.get("/api/review").json()
    item = next(item for item in queue["upcoming"] if item["activity_id"] == lesson["id"])
    due = datetime.fromisoformat(item["due_at"])
    assert due > datetime.now(UTC) + timedelta(hours=12)
