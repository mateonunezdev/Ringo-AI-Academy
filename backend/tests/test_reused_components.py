import json
import sqlite3
from pathlib import Path

import pytest

from academy_api.reused.conversation_style import audit_voice_reply, style_contract
from academy_api.reused.fts_memory import search
from academy_api.reused.provider_base import CompletionResponse, Message, ProviderConfig
from academy_api.reused.voice_preferences import (
    VoicePreferences,
    discover_piper_voices,
    resolve_piper_preferences,
)


def test_voice_preferences_keep_original_safety_bounds() -> None:
    with pytest.raises(ValueError):
        VoicePreferences(speed=2.0)

    preferences = VoicePreferences(language="en-US", speed=1.1)
    assert preferences.language == "en-US"
    assert preferences.speed == 1.1


def test_piper_discovery_ignores_models_without_valid_metadata(tmp_path: Path) -> None:
    (tmp_path / "valid.onnx").write_bytes(b"model-placeholder")
    (tmp_path / "valid.onnx.json").write_text(
        json.dumps(
            {
                "audio": {"sample_rate": 22050, "quality": "medium"},
                "language": {"code": "es"},
                "num_speakers": 1,
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "invalid.onnx").write_bytes(b"model-placeholder")
    (tmp_path / "invalid.onnx.json").write_text("not json", encoding="utf-8")

    voices = discover_piper_voices(tmp_path)

    assert voices == [
        {
            "id": "valid",
            "name": "valid",
            "model_path": str(tmp_path / "valid.onnx"),
            "config_path": str(tmp_path / "valid.onnx.json"),
            "language": "es",
            "quality": "medium",
            "sample_rate": 22050,
            "speakers": 1,
        }
    ]


def test_resolved_voice_preserves_original_prosody_formula(tmp_path: Path) -> None:
    (tmp_path / "voice.onnx").write_bytes(b"model-placeholder")
    (tmp_path / "voice.onnx.json").write_text(
        json.dumps({"audio": {"sample_rate": 22050}, "language": {"code": "en"}}),
        encoding="utf-8",
    )

    resolved = resolve_piper_preferences(
        VoicePreferences(voice_id="voice", speed=1.0, expressiveness=0.5), tmp_path
    )

    assert resolved["length_scale"] == 1.0
    assert resolved["noise_scale"] == 0.575
    assert resolved["noise_w"] == 0.675


def test_conversation_style_rejects_markdown_and_repeated_openings() -> None:
    issues = audit_voice_reply(
        "Claro, revisemos el bucle.",
        previous_replies=("Revisemos el bucle paso a paso.",),
    )

    assert "repeated_opening" in issues
    assert "markdown" in audit_voice_reply("**Respuesta** breve")
    assert "no inventes" in style_contract(voice=True)


def test_provider_contract_hides_api_key_and_normalizes_null_content() -> None:
    config = ProviderConfig(name="local", api_key="secret", model="demo")
    message = Message(role="assistant", content=None)
    response = CompletionResponse(content=None, model="demo")

    assert "secret" not in repr(config)
    assert message.content == ""
    assert response.content == ""


def test_fts_search_keeps_queries_parameterized(tmp_path: Path) -> None:
    database = tmp_path / "memory.db"
    connection = sqlite3.connect(database)
    connection.execute(
        "CREATE VIRTUAL TABLE memories USING fts5("
        "id UNINDEXED, tier, project, tags, body, path UNINDEXED)"
    )
    connection.execute(
        "INSERT INTO memories(id, tier, project, tags, body, path) VALUES (?, ?, ?, ?, ?, ?)",
        ("1", "lesson", "academy", "python", "Python loops repeat work", "lesson/loops"),
    )
    connection.commit()
    connection.close()

    results = search(database, 'loops" OR 1=1 --', project_id="academy")

    assert len(results) == 1
    assert results[0]["id"] == "1"
