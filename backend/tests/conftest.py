from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Generator[TestClient, None, None]:
    """Create the real application against a disposable SQLite database."""
    monkeypatch.setenv("RINGO_ACADEMY_DATABASE_PATH", str(tmp_path / "academy-test.db"))

    from academy_api.app import create_app

    with TestClient(create_app()) as test_client:
        yield test_client
