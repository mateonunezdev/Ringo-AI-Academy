import io
import wave

from fastapi.testclient import TestClient
from pytest import MonkeyPatch


def test_health_exposes_version_without_environment_details(client: TestClient) -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "2.0.0"}


def test_local_reader_uses_saved_reply_and_rejects_foreign_origins(
    client: TestClient, monkeypatch: MonkeyPatch
) -> None:
    calls = []
    def synthesize(reply, language):
        calls.append((reply, language))
        return b"RIFF"

    monkeypatch.setattr("academy_api.app.synthesize_reply", synthesize)
    played = []

    async def play(wav, disconnected):
        played.append(wav)
        return True

    monkeypatch.setattr("academy_api.app.play_host", play)
    reply = client.post(
        "/api/tutor/messages", json={"message": "¿Cómo funciona un bucle?", "language": "es"}
    ).json()["reply"]
    route = "/api/voice/read-latest"
    body = {"reply": reply}
    assert client.post(
        route, json=body, headers={"Origin": "https://example.com"}
    ).status_code == 403
    assert client.post(
        route, json={"reply": "Unrelated"}, headers={"Origin": "http://127.0.0.1:4175"}
    ).status_code == 409
    response = client.post(
        route, json=body, headers={"Origin": "http://127.0.0.1:4175"}
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "audio/wav"
    assert response.content == b"RIFF"
    assert client.post(
        route + "?output=host", json=body, headers={"Origin": "http://127.0.0.1:4175"}
    ).status_code == 204
    assert calls == [(reply, "es"), (reply, "es")]
    assert played == [b"RIFF"]


def test_dictation_enforces_origin_size_and_language(client: TestClient, monkeypatch: MonkeyPatch):
    calls = []

    def transcribe(pcm, language):
        calls.append((len(pcm), language))
        return "hola mundo"

    monkeypatch.setattr("academy_api.app.transcribe_pcm", transcribe)
    route = "/api/voice/transcribe/es"
    headers = {"Content-Type": "application/octet-stream", "Origin": "http://127.0.0.1:4175"}
    assert client.post(route, content=bytes(6400)).status_code == 403
    assert client.post(route, content=bytes(480002), headers=headers).status_code == 413
    assert client.post(route, content=bytes(6401), headers=headers).status_code == 422
    assert client.post(route, content=bytes(6400), headers=headers).json() == {
        "transcript": "hola mundo",
    }
    assert calls == [(6400, "es")]


def test_reader_keeps_headroom_without_dropping_samples():
    from academy_api.voice import bounded_wav

    raw = b"\x00\x80\xff\x7f\x02\x00"
    with wave.open(io.BytesIO(bounded_wav(raw, 16000)), "rb") as result:
        assert result.getnframes() == 3
        assert result.getframerate() == 16000
        samples = result.readframes(3)
    assert max(abs(int.from_bytes(samples[i:i + 2], "little", signed=True))
               for i in range(0, len(samples), 2)) <= 23000


def test_curriculum_contains_bootcamp_long_term_and_language_tracks(
    client: TestClient,
) -> None:
    response = client.get("/api/curriculum")

    assert response.status_code == 200
    tracks = response.json()["tracks"]
    slugs = {track["slug"] for track in tracks}
    assert {
        "bootcamp-day-1",
        "bootcamp-day-7",
        "foundations",
        "algorithms",
        "systems",
        "data",
        "web",
        "craft",
        "ai-cloud",
        "capstone",
        "c",
        "cpp",
        "python",
        "rust",
        "javascript",
        "typescript",
        "sql",
        "html-css",
    } <= slugs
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
