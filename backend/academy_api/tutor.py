# Codex drafted the guided replies and integrated the owner-authored conversation model.
"""Lesson-aware guided tutor with an optional, disabled-by-default HTTP adapter.

The default path is deterministic and explicitly labelled ``local-guided``. It
is not a language model. The optional adapter only runs when the owner sets
``RINGO_ACADEMY_RINGO_ADAPTER_ENABLED=true`` and a URL. It sends a bounded JSON
request, never tools, never filesystem paths, and never credentials.
"""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import urlsplit

import httpx

from academy_api.database import Database
from academy_api.reused.conversation import Conversation

CONVERSATION_KEY = "tutor.conversation"


def fetch_ringo_reply(url: str, payload: dict[str, Any], timeout: float) -> str:
    """Call a separately configured Ringo-compatible endpoint.

    This is intentionally a tiny contract: POST JSON and expect ``{"reply": ...}``.
    It has no tool-calling, filesystem, shell, or autonomous behavior.
    """
    response = httpx.post(url, json=payload, timeout=timeout)
    response.raise_for_status()
    body = response.json()
    reply = body.get("reply") if isinstance(body, dict) else None
    if not isinstance(reply, str) or not reply.strip():
        raise ValueError("Ringo adapter returned no reply")
    return reply.strip()[:4000]


class TutorService:
    def __init__(self, database: Database, settings: Any | None = None):
        self.database = database
        self.settings = settings

    def _load(self) -> Conversation:
        saved = self.database.get_setting(CONVERSATION_KEY)
        if not saved:
            return Conversation()
        try:
            return Conversation.from_dict(json.loads(saved))
        except (json.JSONDecodeError, TypeError, ValueError):
            return Conversation()

    def _save(self, conversation: Conversation) -> None:
        self.database.set_setting(CONVERSATION_KEY, json.dumps(conversation.to_dict()))

    def reply(
        self,
        message: str,
        language: str,
        level: str,
        activity_id: int | None = None,
        mode: str = "auto",
    ) -> dict[str, str]:
        conversation = self._load()
        conversation.add_message(
            "user",
            message,
            {"language": language, "level": level, "activity_id": activity_id, "mode": mode},
        )
        context = self.database.lesson_context(activity_id) if activity_id else None
        provider = "local-guided"
        reply = self._guided_reply(message, language, level, context, mode)
        remote = self._try_ringo(message, language, level, context, mode)
        if remote:
            provider = "ringo-http"
            reply = remote
        conversation.add_message("assistant", reply, {"provider": provider})
        self._save(conversation)
        return {"reply": reply, "provider": provider}

    def _try_ringo(
        self,
        message: str,
        language: str,
        level: str,
        context: dict[str, Any] | None,
        mode: str,
    ) -> str | None:
        settings = self.settings
        if not settings or not getattr(settings, "ringo_adapter_enabled", False):
            return None
        url = getattr(settings, "ringo_adapter_url", "").strip()
        parsed = urlsplit(url)
        if (
            parsed.scheme not in {"http", "https"}
            or not parsed.hostname
            or parsed.username
            or parsed.password
        ):
            return None
        payload = {
            "message": message[:4000],
            "language": language,
            "level": level,
            "mode": mode,
            "lesson_slug": context["slug"] if context else None,
        }
        try:
            return fetch_ringo_reply(
                url, payload, getattr(settings, "ringo_adapter_timeout", 5.0)
            )
        except (httpx.HTTPError, ValueError, TypeError, json.JSONDecodeError):
            # The Academy must remain usable without the optional endpoint.
            return None

    def history(self) -> list[dict]:
        return self._load().messages

    @staticmethod
    def _guided_reply(
        message: str,
        language: str,
        level: str,
        context: dict[str, Any] | None,
        mode: str,
    ) -> str:
        spanish = language.startswith("es")
        if context:
            content = context.get("content", {})
            title = context["title"][language]
            if mode == "hint":
                exercises = content.get("exercises", [])
                hint = (
                    exercises[0]["hint"][language]
                    if exercises
                    else (
                        "Divide el problema en entrada, transformación y resultado."
                        if spanish
                        else "Split the problem into input, transformation, and output."
                    )
                )
                if spanish:
                    return (
                        f"Pista para «{title}»: {hint} "
                        "Intenta un paso pequeño y compara el resultado con tu predicción."
                    )
                return (
                    f"Hint for \"{title}\": {hint} "
                    "Try one small step and compare the result with your prediction."
                )
            if mode == "example":
                examples = content.get("examples", [])
                if examples:
                    item = examples[0]
                    if spanish:
                        return (
                            f"Ejemplo de «{title}» — {item['title'][language]}:\n"
                            f"{item['code']}\n\n{item['explanation'][language]}"
                        )
                    return (
                        f"Example from \"{title}\" — {item['title'][language]}:\n"
                        f"{item['code']}\n\n{item['explanation'][language]}"
                    )
            if mode == "quiz":
                quiz = content.get("quiz", {})
                options = quiz.get("options", [])
                if options:
                    rendered = "\n".join(
                        f"{index + 1}. {option[language]}" for index, option in enumerate(options)
                    )
                    if spanish:
                        return (
                            f"Practiquemos «{title}».\n{quiz['question'][language]}\n"
                            f"{rendered}\n\nResponde en el panel del quiz; "
                            "no revelaré la respuesta."
                        )
                    return (
                        f"Let's practice \"{title}\".\n{quiz['question'][language]}\n"
                        f"{rendered}\n\nAnswer in the quiz panel; I will not reveal the answer."
                    )
            concepts = content.get("concepts", [])
            if mode in {"explain", "auto"}:
                if concepts:
                    first = concepts[0]
                    explanation = first["body"][language]
                    if spanish:
                        return (
                            f"En «{title}», empieza por {first['term'][language]}: "
                            f"{explanation} ¿Puedes explicarlo con un ejemplo propio?"
                        )
                    return (
                        f"In \"{title}\", start with {first['term'][language]}: "
                        f"{explanation} Can you explain it with your own example?"
                    )
                summary = context["summary"][language]
                if spanish:
                    return (
                        f"«{title}»: {summary} "
                        "¿Qué parte ya puedes explicar con un ejemplo pequeño?"
                    )
                return (
                    f"\"{title}\": {summary} "
                    "Which part can you already explain with a small example?"
                )
        words = message.casefold()
        if "loop" in words or "bucle" in words:
            if spanish:
                return (
                    "Un bucle repite un bloque según una secuencia o condición. "
                    "Empieza trazando tres iteraciones a mano y observa qué cambia."
                )
            return (
                "A loop repeats a block while a sequence or condition guides it. "
                "Trace three iterations by hand and notice what changes."
            )
        if "sql" in words or "query" in words or "consulta" in words:
            if spanish:
                return (
                    "Una consulta expresa qué datos necesitas. Identifica primero las "
                    "columnas y filas, luego añade filtros uno por uno."
                )
            return (
                "A query states which data you need. Identify columns and rows first, "
                "then add one filter at a time."
            )
        if spanish:
            return (
                f"Para nivel {level}, divide el problema en entrada, transformación y "
                "resultado. ¿Qué parte puedes explicar ya con un ejemplo pequeño?"
            )
        return (
            f"At {level} level, split the problem into input, transformation, and "
            "output. Which part can you already explain with a small example?"
        )
