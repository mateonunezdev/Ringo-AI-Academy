"""Timed drills, mock exams, and ten-day bootcamp behavior."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from fastapi.testclient import TestClient

from academy_api.curriculum.drills import DRILL_BY_ID, DRILLS
from academy_api.curriculum.exams import EXAM_BY_ID


def _drill(client: TestClient, topic: str = "algorithm") -> dict:
    response = client.get(f"/api/drills?topic={topic}&limit=5")
    assert response.status_code == 200
    return response.json()["drills"][0]


def _correct_answer(drill_id: str) -> str:
    drill = DRILL_BY_ID[drill_id]
    return drill["options"][drill["correct_index"]]["en"]


def test_bootcamp_now_has_ten_days_and_mastery_lessons(client: TestClient) -> None:
    tracks = {track["slug"]: track for track in client.get("/api/curriculum").json()["tracks"]}
    bootcamp = [track for track in tracks.values() if track["mode"] == "bootcamp"]

    assert len(bootcamp) == 10
    assert [track["day"] for track in bootcamp] == list(range(1, 11))
    assert "exam-prep" in tracks
    slugs = {
        activity["slug"]
        for track in tracks.values()
        for activity in track["activities"]
        if activity.get("slug") and not activity["slug"].startswith("legacy-")
    }
    assert "logic-puzzles-truth-tables" in slugs
    assert "debugging-mastery" in slugs
    assert "complexity-search-sort-recursion-drills" in slugs
    assert "algorithm-mock-drills" in slugs
    assert "sql-joins-groupby-having-subqueries" in slugs
    assert "sql-debugging-mock-exam" in slugs

    sql_lesson = next(
        activity
        for track in tracks.values()
        for activity in track["activities"]
        if activity.get("slug") == "sql-joins-groupby-having-subqueries"
    )
    text = sql_lesson["content"]["explanation"]["en"].lower()
    assert "group by" in text and "having" in text and "subquer" in text


def test_drill_catalog_is_bilingual_and_does_not_leak_answers(client: TestClient) -> None:
    response = client.get("/api/drills?topic=algorithm&limit=3")
    assert response.status_code == 200
    payload = response.json()
    assert 1 <= len(payload["drills"]) <= 3
    for drill in payload["drills"]:
        assert drill["id"] and drill["topic"] == "algorithm"
        assert drill["prompt"]["en"] and drill["prompt"]["es"]
        assert len(drill["options"]) >= 3
        assert all(option["en"] and option["es"] for option in drill["options"])
        assert "correct_index" not in drill
        assert "hints" not in drill
        assert "explanation" not in drill


def test_drill_hints_are_graduated_only_after_attempts(client: TestClient) -> None:
    drill = _drill(client, "algorithm")
    route = f"/api/drills/{drill['id']}/submit"

    first = client.post(route, json={"answer": "not the answer", "elapsed_seconds": 12})
    assert first.status_code == 200
    assert first.json()["correct"] is False
    assert first.json()["attempt_count"] == 1
    assert len(first.json()["hints"]) == 1
    assert first.json()["explanation"] is None
    assert first.json()["correct_option"] is None

    second = client.post(route, json={"answer": "still wrong", "elapsed_seconds": 9})
    assert second.json()["attempt_count"] == 2
    assert len(second.json()["hints"]) == 2
    assert second.json()["explanation"] is None

    third = client.post(route, json={"answer": "wrong again", "elapsed_seconds": 7})
    assert third.json()["attempt_count"] == 3
    assert third.json()["explanation"]["en"]
    assert third.json()["correct_option"]["en"] == _correct_answer(drill["id"])

    correct = client.post(
        route,
        json={"answer": _correct_answer(drill["id"]), "elapsed_seconds": 5},
    )
    assert correct.json()["correct"] is True
    assert correct.json()["explanation"]["en"]


def test_drill_summary_recommends_remediation_after_attempts(client: TestClient) -> None:
    drill = _drill(client, "sql")
    for _ in range(2):
        client.post(
            f"/api/drills/{drill['id']}/submit",
            json={"answer": "not the answer", "elapsed_seconds": 10},
        )

    summary = client.get("/api/drills/summary").json()
    assert summary["attempts"] >= 2
    sql = next(item for item in summary["topics"] if item["topic"] == "sql")
    assert sql["attempts"] >= 2
    assert sql["correct"] == 0
    assert sql["accuracy"] == 0
    assert summary["weak_topics"]
    assert summary["weak_topics"][0]["lesson_slugs"]


def test_exam_start_and_submission_returns_rubric_and_review(client: TestClient) -> None:
    exams = client.get("/api/exams").json()["exams"]
    exam = next(item for item in exams if item["id"] == "family-readiness-1")
    started = client.post("/api/exams/family-readiness-1/start")
    assert started.status_code == 201
    attempt = started.json()
    assert attempt["attempt_id"]
    assert attempt["expires_at"]
    assert attempt["duration_minutes"] == exam["duration_minutes"]
    assert len(attempt["questions"]) == exam["question_count"]
    assert all("correct_index" not in question for question in attempt["questions"])

    answers = [
        {"drill_id": question["id"], "answer": _correct_answer(question["id"])}
        for question in attempt["questions"]
    ]
    submitted = client.post(
        f"/api/exams/attempts/{attempt['attempt_id']}/submit",
        json={"answers": answers},
    )
    assert submitted.status_code == 200
    result = submitted.json()
    assert result["score"] == result["max_score"]
    assert result["percentage"] == 100
    assert result["passed"] is True
    assert len(result["review"]) == len(answers)
    assert all(item["correct"] for item in result["review"])
    assert result["rubric"]["sections"]

    fetched = client.get(f"/api/exams/attempts/{attempt['attempt_id']}")
    assert fetched.status_code == 200
    assert fetched.json()["percentage"] == 100

    history = client.get("/api/exams/attempts").json()["attempts"]
    assert any(item["attempt_id"] == attempt["attempt_id"] for item in history)

    retake = client.post("/api/exams/family-readiness-1/start")
    assert retake.status_code == 201
    assert retake.json()["attempt_id"] != attempt["attempt_id"]


def test_exam_wrong_answers_produce_weak_topics_and_remediation(client: TestClient) -> None:
    started = client.post("/api/exams/sql-mastery-1/start").json()
    answers = [
        {"drill_id": question["id"], "answer": "not the answer"}
        for question in started["questions"]
    ]
    result = client.post(
        f"/api/exams/attempts/{started['attempt_id']}/submit",
        json={"answers": answers},
    ).json()

    assert result["score"] == 0
    assert result["passed"] is False
    assert result["weak_topics"]
    assert all(item["lesson_slugs"] for item in result["weak_topics"])
    assert all(item["correct_option"]["en"] for item in result["review"])


def test_exam_rejects_a_second_submission(client: TestClient) -> None:
    started = client.post("/api/exams/algorithm-mastery-1/start").json()
    route = f"/api/exams/attempts/{started['attempt_id']}/submit"
    first = client.post(route, json={"answers": []})
    assert first.status_code == 200
    second = client.post(route, json={"answers": []})
    assert second.status_code == 409
    assert client.post("/api/exams/unknown-exam/start").status_code == 404


def test_server_records_a_late_exam_submission_as_timed_out(client: TestClient) -> None:
    started = client.post("/api/exams/sql-mastery-1/start").json()
    database = client.app.state.database
    expired = (datetime.now(UTC) - timedelta(minutes=1)).isoformat()
    with database.connection() as connection:
        connection.execute(
            "UPDATE exam_attempts SET expires_at = ? WHERE id = ?",
            (expired, started["attempt_id"]),
        )

    result = client.post(
        f"/api/exams/attempts/{started['attempt_id']}/submit",
        json={"answers": []},
    ).json()

    assert result["timed_out"] is True
    assert result["submitted_at"] is not None
    assert result["score"] == 0
    assert result["max_score"] == len(started["questions"])


def test_mastery_catalog_covers_logic_algorithms_and_sql() -> None:
    topics = {drill["topic"] for drill in DRILLS}
    assert {"logic", "algorithm", "sql"} <= topics
    assert len(EXAM_BY_ID) >= 3
    text = [
        (
            drill["prompt"]["en"]
            + " "
            + " ".join(option["en"] for option in drill["options"])
        ).lower()
        for drill in DRILLS
    ]
    assert any("group by" in item for item in text)
    assert any("complexity" in item for item in text)
