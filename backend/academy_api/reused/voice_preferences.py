"""Voice controls adapted from the owner-authored Ringo codebase.

Source: services/ringo-core/ringo_core/voice/preferences.py
Snapshot: 76090800dd74a3f131f079374305b3141a2234b1
Author: Mateo Daniel Núñez
AI assistance: removed the commercial database dependency and private default
model path; added a language field validated and stored by the Academy API.
"""

import json
import logging
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)


class VoicePreferences(BaseModel):
    voice_id: str = "browser-default"
    language: str = Field(default="es-EC", min_length=2, max_length=20)
    speed: float = Field(default=1.0, ge=0.75, le=1.25)
    volume: float = Field(default=1.0, ge=0.5, le=1.0)
    expressiveness: float = Field(default=0.72, ge=0.0, le=1.0)
    delivery_style: Literal["tutor", "professional", "neutral"] = "tutor"
    microphone_mode: Literal["off", "foreground"] = "foreground"


def discover_piper_voices(voices_dir: Path | str | None = None) -> list[dict]:
    if voices_dir is None:
        return []
    root = Path(voices_dir)
    voices: list[dict] = []
    if not root.is_dir():
        return voices

    for model_path in sorted(root.glob("*.onnx")):
        config_path = Path(f"{model_path}.json")
        if not config_path.is_file():
            continue
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            logger.warning("Skipping invalid Piper config: %s", config_path)
            continue
        voice_id = model_path.stem
        audio = config.get("audio", {})
        language = config.get("language", {})
        voices.append(
            {
                "id": voice_id,
                "name": voice_id.replace("_", " ").replace("-", " "),
                "model_path": str(model_path),
                "config_path": str(config_path),
                "language": language.get("code", "unknown"),
                "quality": audio.get("quality", "unknown"),
                "sample_rate": int(audio.get("sample_rate", 0)),
                "speakers": int(config.get("num_speakers", 1)),
            }
        )
    return voices


def resolve_piper_preferences(
    preferences: VoicePreferences,
    voices_dir: Path | str | None = None,
) -> dict:
    catalog = {voice["id"]: voice for voice in discover_piper_voices(voices_dir)}
    voice = catalog.get(preferences.voice_id)
    if not voice:
        raise ValueError(f"Unknown Piper voice: {preferences.voice_id}")
    expression = preferences.expressiveness
    return {
        **voice,
        "speed": preferences.speed,
        "length_scale": round(1.0 / preferences.speed, 3),
        "volume": preferences.volume,
        "expressiveness": expression,
        "noise_scale": round(0.35 + (expression * 0.45), 3),
        "noise_w": round(0.45 + (expression * 0.45), 3),
    }
