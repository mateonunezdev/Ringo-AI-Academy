# Codex drafted the guided replies and integrated the owner-authored conversation model.
import json

from academy_api.database import Database
from academy_api.reused.conversation import Conversation

CONVERSATION_KEY = "tutor.conversation"


class TutorService:
    def __init__(self, database: Database):
        self.database = database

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

    def reply(self, message: str, language: str, level: str) -> dict[str, str]:
        conversation = self._load()
        conversation.add_message("user", message, {"language": language, "level": level})
        reply = self._guided_reply(message, language, level)
        conversation.add_message("assistant", reply, {"provider": "local-guided"})
        self._save(conversation)
        return {"reply": reply, "provider": "local-guided"}

    def history(self) -> list[dict]:
        return self._load().messages

    @staticmethod
    def _guided_reply(message: str, language: str, level: str) -> str:
        words = message.casefold()
        spanish = language.startswith("es")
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
