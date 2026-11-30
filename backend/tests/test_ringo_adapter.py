"""The optional Ringo HTTP adapter is opt-in, bounded, and fail-safe."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import ClassVar

import httpx
import pytest

from academy_api.database import Database
from academy_api.tutor import TutorService, fetch_ringo_reply


def _service(tmp_path: Path, **overrides) -> TutorService:
    database = Database(tmp_path / "adapter.db")
    database.initialize()
    settings = SimpleNamespace(
        ringo_adapter_enabled=overrides.get("enabled", True),
        ringo_adapter_url=overrides.get("url", "http://127.0.0.1:9999/tutor"),
        ringo_adapter_timeout=1.0,
    )
    return TutorService(database, settings)


def test_adapter_uses_configured_endpoint_and_labels_provider(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = []

    def remote(url, payload, timeout):
        calls.append((url, payload, timeout))
        return "A remote Ringo-compatible reply."

    monkeypatch.setattr("academy_api.tutor.fetch_ringo_reply", remote)
    service = _service(tmp_path)

    result = service.reply("Explain variables", "en", "beginner")

    assert result["provider"] == "ringo-http"
    assert result["reply"] == "A remote Ringo-compatible reply."
    assert calls[0][0] == "http://127.0.0.1:9999/tutor"
    assert calls[0][1]["lesson_slug"] is None


def test_adapter_failure_falls_back_to_guided_mode(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def unavailable(url, payload, timeout):
        raise httpx.ConnectError("offline")

    monkeypatch.setattr("academy_api.tutor.fetch_ringo_reply", unavailable)
    service = _service(tmp_path)

    result = service.reply("Explain variables", "en", "beginner")

    assert result["provider"] == "local-guided"
    assert "input, transformation" in result["reply"]


def test_adapter_requires_an_http_url(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls = []

    def remote(url, payload, timeout):
        calls.append(url)
        return "unexpected"

    monkeypatch.setattr("academy_api.tutor.fetch_ringo_reply", remote)
    for bad_url in (
        "file:///home/adnuneza/Ringo",
        "http://user:password@127.0.0.1:9999/tutor",
        "not-a-url",
    ):
        service = _service(tmp_path, url=bad_url)
        result = service.reply("Explain variables", "en", "beginner")
        assert result["provider"] == "local-guided"

    assert calls == []


class _MockRingoHandler(BaseHTTPRequestHandler):
    """Local HTTP double for the documented request/response contract."""

    received: ClassVar[list[dict]] = []
    reply: str = "A mock Ringo contract reply."

    def do_POST(self) -> None:
        length = int(self.headers.get("content-length", "0"))
        payload = json.loads(self.rfile.read(length) or b"{}")
        type(self).received.append(payload)
        body = (
            json.dumps({"nope": True}).encode()
            if self.path == "/invalid"
            else json.dumps({"reply": type(self).reply}).encode()
        )
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        return


@pytest.fixture()
def mock_ringo_server():
    _MockRingoHandler.received = []
    server = ThreadingHTTPServer(("127.0.0.1", 0), _MockRingoHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def test_mock_server_satisfies_the_documented_contract(mock_ringo_server: str) -> None:
    payload = {
        "message": "Explain joins",
        "language": "en",
        "level": "beginner",
        "mode": "hint",
        "lesson_slug": "sql-joins-groupby-having-subqueries",
    }
    reply = fetch_ringo_reply(f"{mock_ringo_server}/tutor", payload, 2.0)

    assert reply == _MockRingoHandler.reply
    assert _MockRingoHandler.received == [payload]
    with pytest.raises(ValueError):
        fetch_ringo_reply(f"{mock_ringo_server}/invalid", payload, 2.0)


def test_tutor_uses_mock_http_endpoint_when_enabled(
    tmp_path: Path, mock_ringo_server: str
) -> None:
    database = Database(tmp_path / "mock-http.db")
    database.initialize()
    settings = SimpleNamespace(
        ringo_adapter_enabled=True,
        ringo_adapter_url=f"{mock_ringo_server}/tutor",
        ringo_adapter_timeout=2.0,
    )

    result = TutorService(database, settings).reply("Explain SQL", "en", "beginner")

    assert result["provider"] == "ringo-http"
    assert result["reply"] == _MockRingoHandler.reply
    assert _MockRingoHandler.received[0]["lesson_slug"] is None
