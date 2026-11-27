"""Conversation style audit reused from the owner-authored Ringo codebase.

Source: services/ringo-core/ringo_core/voice/conversation_style.py
Snapshot: 76090800dd74a3f131f079374305b3141a2234b1
Author: Mateo Daniel Núñez
AI assistance: product-facing wording changed from owner assistant to tutor.
"""

import re
import unicodedata

MAX_VOICE_WORDS = 55
MAX_VOICE_SENTENCES = 3

_MARKDOWN_MARKERS = re.compile(
    r"(^|\s)(?:#{1,6}\s|[-*]\s|\*\*|__|`{1,3}|\[[^\]]+\]\([^)]+\))"
)
_OPENING_FILLERS = {
    "claro",
    "por",
    "supuesto",
    "desde",
    "luego",
    "bueno",
    "vale",
    "ok",
    "okay",
    "hola",
    "buenas",
}


def normalize_words(text: str) -> list[str]:
    value = unicodedata.normalize("NFKD", text or "")
    value = "".join(char for char in value if not unicodedata.combining(char))
    value = value.lower()
    return re.findall(r"[a-z0-9ñ]+", value)


def opening_signature(text: str, size: int = 2) -> tuple[str, ...]:
    words = [word for word in normalize_words(text) if word not in _OPENING_FILLERS]
    return tuple(words[:size])


def audit_voice_reply(
    text: str,
    previous_replies: tuple[str, ...] | list[str] = (),
    *,
    max_words: int = MAX_VOICE_WORDS,
) -> list[str]:
    issues: list[str] = []
    value = (text or "").strip()
    if not value:
        return ["empty"]
    words = normalize_words(value)
    if len(words) > max_words:
        issues.append(f"too_long:{len(words)}>{max_words}")
    sentences = [part for part in re.split(r"[.!?]+", value) if part.strip()]
    if len(sentences) > MAX_VOICE_SENTENCES:
        issues.append(f"too_many_sentences:{len(sentences)}>{MAX_VOICE_SENTENCES}")
    if _MARKDOWN_MARKERS.search(value):
        issues.append("markdown")
    if value.count("?") > 1:
        issues.append("multiple_questions")
    signature = opening_signature(value)
    repeated = {
        opening_signature(previous) for previous in previous_replies if previous.strip()
    }
    if signature and signature in repeated:
        issues.append("repeated_opening")
    return issues


def style_contract(voice: bool = True, compact: bool = False) -> str:
    if compact:
        suffix = "; sin Markdown" if voice else ""
        return (
            "Tono cálido y profesional; varía la apertura; una sola pregunta si "
            f"falta un dato; acepta correcciones; no inventes{suffix}."
        )
    base = (
        "Tono cálido y profesional. Varía la apertura entre respuestas. Si falta "
        "un dato indispensable, haz una sola pregunta breve. Acepta correcciones "
        "del estudiante y no inventes acciones, fechas, cifras ni resultados."
    )
    return f"{base} Evita Markdown en respuestas de voz." if voice else base
