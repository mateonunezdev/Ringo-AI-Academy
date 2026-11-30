# API reference

The development OpenAPI interface is available at `/api/docs`.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Version and health |
| GET | `/api/curriculum` | Bootcamp, long-term, and lab paths with rich bilingual lesson content |
| GET | `/api/dashboard` | Real aggregate progress, tasks, and due-review counts |
| POST | `/api/activities/{id}/complete` | Idempotent completion; schedules a next-day review |
| POST | `/api/activities/{id}/submit` | Quiz scoring, localized feedback, attempt record, adaptive review |
| GET | `/api/review` | Due and upcoming adaptive-review items |
| POST | `/api/review/{id}` | Reschedule after `{"remembered": true|false}` |
| GET | `/api/drills?topic=logic|algorithm|sql&limit=8` | Public timed-drill catalog without answers or hints |
| POST | `/api/drills/{id}/submit` | Score a drill, persist the attempt, reveal graduated hints only after the attempt |
| GET | `/api/drills/summary` | Attempt counts, per-topic accuracy, weak topics, remediation slugs |
| GET | `/api/exams` | Mock-exam templates, durations, pass marks, and sections |
| POST | `/api/exams/{exam_id}/start` | Start a persistent timed attempt (a retake starts a new one) and return questions without answers |
| GET | `/api/exams/attempts` | Submitted-attempt history |
| GET | `/api/exams/attempts/{id}` | Stored attempt, rubric, review, weak topics, and timed-out flag |
| POST | `/api/exams/attempts/{id}/submit` | Score answers once, persist the rubric/review, and record `timed_out` if the expiry passed |
| GET/POST | `/api/tasks` | List or create study tasks |
| GET | `/api/tutor/history` | Local tutor history |
| POST | `/api/tutor/messages` | Lesson-aware guided tutor. Optional `activity_id` and `mode` (`auto`, `explain`, `example`, `hint`, `quiz`). |
| GET/PUT | `/api/voice/preferences` | Validated voice settings |
| POST | `/api/voice/read-latest` | Latest saved reply as WAV. `?output=host` uses PipeWire when available and returns 204 after playback. Requires an allowed Origin and matching JSON `reply`. |
| POST | `/api/voice/read` | Read arbitrary notebook/tutor text as WAV. Requires an allowed Origin; JSON `{text, language}`; bounded to 4,000 characters. |
| GET | `/api/voice/transcribe/{en\|es}` | Availability of the local Vosk model. |
| POST | `/api/voice/transcribe/{en\|es}` | Local in-memory transcription. Allowed Origin, `application/octet-stream`, mono little-endian PCM16 at 16 kHz, 6,400–480,000 bytes. |

Quiz options are returned as bilingual text without the correct index. The
server scores answers and returns localized feedback. Curriculum responses
include `slug`, `mode`, `day`, `estimated_minutes`, and structured `content`.

The API has no authentication because version 2.0.0 is loopback-only. Do not
expose it to the internet. The optional Ringo adapter is disabled by default;
see `docs/EDUCATION_V2.md`.
