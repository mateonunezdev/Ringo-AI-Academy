# API reference

The development OpenAPI interface is available at `/api/docs`.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Version and health |
| GET | `/api/curriculum` | Tracks, activities, completion state |
| GET | `/api/dashboard` | Real aggregate progress and counts |
| POST | `/api/activities/{id}/complete` | Idempotent completion |
| POST | `/api/activities/{id}/submit` | Quiz feedback |
| GET/POST | `/api/tasks` | List or create study tasks |
| GET | `/api/tutor/history` | Local tutor history |
| POST | `/api/tutor/messages` | Guided tutor response |
| GET/PUT | `/api/voice/preferences` | Validated voice settings |
| POST | `/api/voice/read-latest` | Latest saved reply as WAV. `?output=host` uses PipeWire when available and returns 204 after playback. Requires an allowed Origin and matching JSON `reply`. |
| GET | `/api/voice/transcribe/{en\|es}` | Availability of the local Vosk model. |
| POST | `/api/voice/transcribe/{en\|es}` | Local in-memory transcription. Allowed Origin, `application/octet-stream`, mono little-endian PCM16 at 16 kHz, 6,400–480,000 bytes. |

The API has no authentication because version 1.0.0 is loopback-only. Do not
expose it to the internet.
