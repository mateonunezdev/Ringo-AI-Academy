# Codex drafted the Academy API and integrated the adapted voice preference model.
import json
import shutil
import subprocess
from contextlib import asynccontextmanager
from datetime import date
from threading import Lock
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, StringConstraints, field_validator

from academy_api import __version__
from academy_api.database import Database
from academy_api.reused.voice_preferences import VoicePreferences
from academy_api.settings import Settings
from academy_api.tutor import TutorService

TrimmedTitle = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)
]


class AnswerRequest(BaseModel):
    answer: str = Field(min_length=1, max_length=500)


class TaskRequest(BaseModel):
    title: TrimmedTitle
    due_date: date | None = None


class ReadReplyRequest(BaseModel):
    reply: str = Field(min_length=1, max_length=1600)


class TutorRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    language: Literal["en", "es"] = "es"
    level: Literal["beginner", "intermediate", "advanced"] = "beginner"

    @field_validator("message")
    @classmethod
    def _message_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("message must not be blank")
        return value.strip()


def create_app() -> FastAPI:
    settings = Settings()
    database = Database(settings.database_path)
    local_reader = Lock()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        database.initialize()
        app.state.database = database
        app.state.tutor = TutorService(database)
        yield

    app = FastAPI(
        title="Ringo AI Academy API",
        version=__version__,
        docs_url="/api/docs",
        redoc_url=None,
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.origin_list,
        allow_credentials=False,
        allow_methods=["GET", "POST", "PUT"],
        allow_headers=["Content-Type"],
    )

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "camera=(), geolocation=()"
        return response

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "version": __version__}

    @app.get("/api/curriculum")
    def curriculum(request: Request) -> dict:
        return request.app.state.database.curriculum()

    @app.get("/api/dashboard")
    def dashboard(request: Request) -> dict:
        result = request.app.state.database.dashboard()
        result["tutor_messages"] = len(request.app.state.tutor.history())
        return result

    @app.post("/api/activities/{activity_id}/complete")
    def complete_activity(activity_id: int, request: Request) -> dict[str, bool]:
        completed = request.app.state.database.complete_activity(activity_id)
        if completed is None:
            raise HTTPException(status_code=404, detail="Activity not found")
        return {"completed": completed}

    @app.post("/api/activities/{activity_id}/submit")
    def submit_activity(activity_id: int, payload: AnswerRequest, request: Request) -> dict:
        result = request.app.state.database.submit_answer(activity_id, payload.answer)
        if result is None:
            raise HTTPException(status_code=404, detail="Activity not found")
        return result

    @app.get("/api/tasks")
    def tasks(request: Request) -> list[dict]:
        return request.app.state.database.list_tasks()

    @app.post("/api/tasks", status_code=status.HTTP_201_CREATED)
    def create_task(payload: TaskRequest, request: Request) -> dict:
        return request.app.state.database.create_task(
            payload.title, payload.due_date.isoformat() if payload.due_date else None
        )

    @app.get("/api/tutor/history")
    def tutor_history(request: Request) -> list[dict]:
        return request.app.state.tutor.history()

    @app.post("/api/tutor/messages", status_code=status.HTTP_201_CREATED)
    def tutor_message(payload: TutorRequest, request: Request) -> dict[str, str]:
        return request.app.state.tutor.reply(payload.message, payload.language, payload.level)

    @app.post("/api/voice/read-latest", status_code=status.HTTP_204_NO_CONTENT)
    def read_latest_reply(payload: ReadReplyRequest, request: Request) -> None:
        # Codex fallback for the existing tutor, limited to its last saved answer.
        if request.headers.get("origin") not in settings.origin_list:
            raise HTTPException(403, "Academy origin required")
        turns = request.app.state.tutor.history()
        if (
            len(turns) < 2
            or turns[-1]["role"] != "assistant"
            or turns[-1]["content"] != payload.reply
        ):
            raise HTTPException(409, "Reply is no longer current")
        language = "es" if turns[-2].get("metadata", {}).get("language") == "es" else "en"
        executable = shutil.which("spd-say")
        if not executable:
            raise HTTPException(503, "Local reader unavailable")
        if not local_reader.acquire(blocking=False):
            raise HTTPException(409, "Local reader busy")
        try:
            subprocess.run(  # noqa: S603
                [executable, "-N", "ringo-academy", "-o", "espeak-ng", "-w",
                 "-l", language, "--", payload.reply],
                check=True,
                timeout=25,
                capture_output=True,
            )
        except (OSError, subprocess.SubprocessError) as error:
            raise HTTPException(503, "Local reader unavailable") from error
        finally:
            local_reader.release()

    @app.get("/api/voice/preferences")
    def voice_preferences(request: Request) -> VoicePreferences:
        saved = request.app.state.database.get_setting("voice.preferences")
        return VoicePreferences.model_validate_json(saved) if saved else VoicePreferences()

    @app.put("/api/voice/preferences")
    def save_voice_preferences(payload: VoicePreferences, request: Request) -> VoicePreferences:
        request.app.state.database.set_setting(
            "voice.preferences", json.dumps(payload.model_dump())
        )
        return payload

    return app


app = create_app()
