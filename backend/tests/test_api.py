from fastapi.testclient import TestClient


def test_health_exposes_version_without_environment_details(client: TestClient) -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0.0"}


def test_curriculum_contains_eight_supported_tracks_in_both_languages(
    client: TestClient,
) -> None:
    response = client.get("/api/curriculum")

    assert response.status_code == 200
    tracks = response.json()["tracks"]
    assert [track["slug"] for track in tracks] == [
        "c",
        "cpp",
        "python",
        "rust",
        "javascript",
        "typescript",
        "sql",
        "html-css",
    ]
    assert all(track["title"]["en"] and track["title"]["es"] for track in tracks)
    assert all(track["lesson_count"] >= 1 for track in tracks)


def test_completing_activity_updates_real_dashboard_progress(client: TestClient) -> None:
    before = client.get("/api/dashboard").json()
    activity_id = client.get("/api/curriculum").json()["tracks"][0]["activities"][0]["id"]

    completion = client.post(f"/api/activities/{activity_id}/complete")
    after = client.get("/api/dashboard").json()

    assert completion.status_code == 200
    assert completion.json()["completed"] is True
    assert after["completed_activities"] == before["completed_activities"] + 1
    assert after["total_activities"] == before["total_activities"]
    assert after["progress_percent"] > before["progress_percent"]


def test_activity_completion_is_idempotent(client: TestClient) -> None:
    activity_id = client.get("/api/curriculum").json()["tracks"][0]["activities"][0]["id"]

    client.post(f"/api/activities/{activity_id}/complete")
    client.post(f"/api/activities/{activity_id}/complete")

    assert client.get("/api/dashboard").json()["completed_activities"] == 1


def test_quiz_feedback_is_derived_from_saved_activity(client: TestClient) -> None:
    tracks = client.get("/api/curriculum").json()["tracks"]
    quiz = next(
        activity
        for track in tracks
        for activity in track["activities"]
        if activity["kind"] == "quiz"
    )

    wrong = client.post(f"/api/activities/{quiz['id']}/submit", json={"answer": "wrong"})
    correct = client.post(
        f"/api/activities/{quiz['id']}/submit", json={"answer": quiz["options"][0]}
    )

    assert wrong.status_code == 200
    assert wrong.json()["correct"] is False
    assert correct.json()["correct"] is True
    assert correct.json()["completed"] is True


def test_study_tasks_validate_and_persist(client: TestClient) -> None:
    invalid = client.post("/api/tasks", json={"title": "   ", "due_date": None})
    created = client.post(
        "/api/tasks", json={"title": "Review Python loops", "due_date": "2026-12-01"}
    )
    tasks = client.get("/api/tasks")

    assert invalid.status_code == 422
    assert created.status_code == 201
    assert tasks.json() == [
        {
            "id": created.json()["id"],
            "title": "Review Python loops",
            "due_date": "2026-12-01",
            "completed": False,
        }
    ]


def test_local_tutor_guides_instead_of_claiming_external_ai(client: TestClient) -> None:
    response = client.post(
        "/api/tutor/messages",
        json={"message": "How do Python loops work?", "language": "en", "level": "beginner"},
    )
    history = client.get("/api/tutor/history")

    assert response.status_code == 201
    payload = response.json()
    assert payload["provider"] == "local-guided"
    assert "loop" in payload["reply"].lower()
    assert len(history.json()) == 2
    assert [entry["role"] for entry in history.json()] == ["user", "assistant"]


def test_tutor_rejects_oversized_messages(client: TestClient) -> None:
    response = client.post(
        "/api/tutor/messages",
        json={"message": "x" * 4001, "language": "en", "level": "beginner"},
    )

    assert response.status_code == 422
