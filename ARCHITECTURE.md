# Architecture

## System shape

```text
Browser (React, Web Speech API)
        │ validated JSON over localhost
        ▼
FastAPI boundary (Pydantic, CORS, headers)
        │ parameterized SQL
        ▼
Independent SQLite database
```

The frontend and API are separate processes with independent dependencies. The
API binds to loopback by default. No code imports from or reads the private
Ringo repository at runtime.

## Modules

- `frontend/src/App.tsx`: UI state, accessibility, theme, language, voice actions.
- `frontend/src/api.ts`: typed fetch boundary and stable error handling.
- `backend/academy_api/app.py`: HTTP models, routes, CORS, security headers.
- `backend/academy_api/database.py`: schema, seeds, transactions, repositories.
- `backend/academy_api/tutor.py`: deterministic offline educational guidance.
- `backend/academy_api/reused/`: owner-authored logic adapted under provenance.

## Decisions

- SQLite keeps local installation simple and makes tests disposable.
- The tutor has a useful no-key mode; external AI is not required.
- Learner code is displayed but never executed. A future code runner must be a
  separate, non-root sandbox with CPU, memory, time, network, and filesystem limits.
- CORS narrows browser origins but does not establish identity. Public deployment
  is blocked until authentication and per-user authorization are designed.
- Voice is progressive enhancement; text is the reliable baseline.

## Data

Tracks and activities are seeded once. Progress is idempotent by primary key.
Tasks are validated to 160 characters. Tutor messages are limited to 4,000
characters per request and serialized in the settings table through the reused
conversation model. Runtime data stays under ignored `data/`.
