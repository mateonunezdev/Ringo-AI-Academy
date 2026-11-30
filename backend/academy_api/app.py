# Codex drafted the Academy API and integrated the adapted voice preference model.
import asyncio
import json
from contextlib import asynccontextmanager
from datetime import date
from threading import Lock
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Request, Response, status
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, StringConstraints, field_validator

from academy_api import __version__
from academy_api.database import Database
from academy_api.reused.voice_preferences import VoicePreferences
from academy_api.settings import Settings
from academy_api.tutor import TutorService
from academy_api.voice import (
    MAX_PCM,
    VoiceUnavailable,
    dictation_available,
    play_host,
    synthesize_reply,
    transcribe_pcm,
)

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


class ReadTextRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    language: Literal["en", "es"] = "en"

    @field_validator("text")
    @classmethod
    def _text_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("text must not be blank")
        return value.strip()


class ReviewRequest(BaseModel):
    remembered: bool


class DrillSubmitRequest(BaseModel):
    answer: str = Field(min_length=1, max_length=500)
    elapsed_seconds: int = Field(ge=0, le=3600)


class ExamAnswer(BaseModel):
    drill_id: str = Field(min_length=1, max_length=80)
    answer: str = Field(default="", max_length=500)


class ExamSubmitRequest(BaseModel):
    answers: list[ExamAnswer] = Field(default_factory=list, max_length=100)


class TutorRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    language: Literal["en", "es"] = "es"
    level: Literal["beginner", "intermediate", "advanced"] = "beginner"
    activity_id: int | None = Field(default=None, ge=1)
    mode: Literal["auto", "explain", "example", "hint", "quiz"] = "auto"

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
    local_dictation = Lock()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        database.initialize()
        app.state.database = database
        app.state.tutor = TutorService(database, settings)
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

    @app.get("/api/review")
    def review(request: Request) -> dict:
        return request.app.state.database.review_queue()

    @app.post("/api/review/{activity_id}")
    def review_activity(activity_id: int, payload: ReviewRequest, request: Request) -> dict:
        result = request.app.state.database.review_activity(activity_id, payload.remembered)
        if result is None:
            raise HTTPException(status_code=404, detail="Activity not found")
        return result

    @app.get("/api/drills")
    def drills(
        request: Request,
        topic: Literal["logic", "algorithm", "sql"] | None = None,
        limit: int = 8,
    ) -> dict:
        return request.app.state.database.list_drills(topic, limit)

    @app.post("/api/drills/{drill_id}/submit")
    def submit_drill(
        drill_id: str, payload: DrillSubmitRequest, request: Request
    ) -> dict:
        result = request.app.state.database.submit_drill(
            drill_id, payload.answer, payload.elapsed_seconds
        )
        if result is None:
            raise HTTPException(status_code=404, detail="Drill not found")
        return result

    @app.get("/api/drills/summary")
    def drill_summary(request: Request) -> dict:
        return request.app.state.database.drill_summary()

    @app.get("/api/exams")
    def exams(request: Request) -> dict:
        return request.app.state.database.list_exams()

    @app.post("/api/exams/{exam_id}/start", status_code=status.HTTP_201_CREATED)
    def start_exam(exam_id: str, request: Request) -> dict:
        result = request.app.state.database.start_exam(exam_id)
        if result is None:
            raise HTTPException(status_code=404, detail="Exam not found")
        return result

    @app.get("/api/exams/attempts")
    def exam_attempts(request: Request) -> dict:
        return request.app.state.database.exam_attempts()

    @app.get("/api/exams/attempts/{attempt_id}")
    def exam_attempt(attempt_id: int, request: Request) -> dict:
        result = request.app.state.database.exam_attempt(attempt_id)
        if result is None:
            raise HTTPException(status_code=404, detail="Exam attempt not found")
        return result

    @app.post("/api/exams/attempts/{attempt_id}/submit")
    def submit_exam(attempt_id: int, payload: ExamSubmitRequest, request: Request) -> dict:
        existing = request.app.state.database.exam_attempt(attempt_id)
        if existing is None:
            raise HTTPException(status_code=404, detail="Exam attempt not found")
        if existing["submitted_at"] is not None:
            raise HTTPException(status_code=409, detail="Exam already submitted")
        answers = {answer.drill_id: answer.answer for answer in payload.answers}
        result = request.app.state.database.submit_exam(attempt_id, answers)
        if result is None:
            raise HTTPException(status_code=409, detail="Exam cannot be submitted")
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
        return request.app.state.tutor.reply(
            payload.message,
            payload.language,
            payload.level,
            payload.activity_id,
            payload.mode,
        )

    def require_voice_origin(request: Request) -> None:
        if request.headers.get("origin") not in settings.origin_list:
            raise HTTPException(403, "Academy origin required")

    @app.post("/api/voice/read-latest")
    async def read_latest_reply(
        payload: ReadReplyRequest, request: Request, output: Literal["wav", "host"] = "wav"
    ) -> Response:
        require_voice_origin(request)
        turns = request.app.state.tutor.history()
        if (
            len(turns) < 2
            or turns[-1]["role"] != "assistant"
            or turns[-1]["content"] != payload.reply
        ):
            raise HTTPException(409, "Reply is no longer current")
        language = "es" if turns[-2].get("metadata", {}).get("language") == "es" else "en"
        if not local_reader.acquire(blocking=False):
            raise HTTPException(409, "Local reader busy")
        try:
            wav = await run_in_threadpool(synthesize_reply, payload.reply, language)
            if output == "host" and await play_host(wav, request.is_disconnected):
                return Response(status_code=204, headers={"Cache-Control": "no-store"})
        except VoiceUnavailable as error:
            raise HTTPException(503, "Local reader unavailable") from error
        finally:
            local_reader.release()
        return Response(wav, media_type="audio/wav", headers={"Cache-Control": "no-store"})

    @app.post("/api/voice/read")
    async def read_text(payload: ReadTextRequest, request: Request) -> Response:
        require_voice_origin(request)
        if not local_reader.acquire(blocking=False):
            raise HTTPException(409, "Local reader busy")
        try:
            wav = await run_in_threadpool(
                synthesize_reply, payload.text, payload.language
            )
        except VoiceUnavailable as error:
            raise HTTPException(503, "Local reader unavailable") from error
        finally:
            local_reader.release()
        return Response(wav, media_type="audio/wav", headers={"Cache-Control": "no-store"})

    @app.get("/api/voice/transcribe/{language}")
    def voice_ready(language: Literal["en", "es"]) -> dict[str, bool]:
        return {"available": dictation_available(language)}

    @app.post("/api/voice/transcribe/{language}")
    async def dictation(
        language: Literal["en", "es"], request: Request, response: Response
    ) -> dict[str, str]:
        require_voice_origin(request)
        if request.headers.get("content-type") != "application/octet-stream":
            raise HTTPException(415, "Expected PCM16 audio")
        if not local_dictation.acquire(blocking=False):
            raise HTTPException(409, "Local dictation busy")
        try:
            pcm = bytearray()
            try:
                async with asyncio.timeout(5):
                    async for chunk in request.stream():
                        if len(pcm) + len(chunk) > MAX_PCM:
                            raise HTTPException(413, "Audio exceeds 15 seconds")
                        pcm.extend(chunk)
            except TimeoutError as error:
                raise HTTPException(408, "Audio upload timed out") from error
            if len(pcm) < 6400 or len(pcm) % 2:
                raise HTTPException(422, "Expected at least 200 ms of mono 16 kHz PCM16")
            transcript = await run_in_threadpool(transcribe_pcm, bytes(pcm), language)
            response.headers["Cache-Control"] = "no-store"
            return {"transcript": transcript}
        except VoiceUnavailable as error:
            raise HTTPException(503, "Local dictation unavailable") from error
        finally:
            local_dictation.release()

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
