# Ringo AI Academy

#### Video Demo: URL pending owner recording and upload

#### Description

Ringo AI Academy is an independent, bilingual educational edition derived from
the Ringo AI ecosystem. Its tutor uses an adapted Ringo conversation
model. The API uses the adapted voice-preference model for its settings
endpoint. Three other Ringo components are retained and tested as
standalone code. It is not affiliated with or endorsed by Harvard
University. The project is designed as a CS50x 2026 final project, a public
educational tool, and an open-source portfolio project, but it remains local and
private until the owner completes academic and publication approvals.

The product solves a practical problem: beginning programmers often move among
unconnected tutorials, generic chat tools, task managers, and progress sheets.
Ringo AI Academy combines those activities in one calm learning workspace. The
left side is a connected route through C, C++, Python, Rust, JavaScript,
TypeScript, SQL, and HTML/CSS. The center contains the active lesson or
checkpoint and a progress indicator calculated from persisted completions. The
right side contains Ringo AI Tutor and a compact study plan. The interface can
switch between English and Spanish and between light and dark themes without
losing the current activity.

The web client lets learners mark an activity complete. The backend can score
quiz answers through its API, while the web client displays checkpoints as
prompts with manual completion. The study plan shows locally saved tasks.

The tutor works without a commercial API. Its built-in guided mode recognizes
common learning topics and responds with a mental model and a next step instead
of pretending to be a remote model. Messages are saved in the Academy's own
SQLite database through the adapted Ringo conversation model and
reappear when the workspace reloads. The optional offline voice setup uses
Piper to generate a complete WAV for the reply's language. Academy plays it
once through PipeWire when available or through the browser. Dictation requires
explicit activation and browser microphone
permission. Academy stops the microphone on cancel, page exit or after 15
seconds. Vosk transcribes on this computer in the selected interface language.
Audio is processed in memory. The transcript is an editable draft until
the student sends it. Text always remains available. The voice preference
API remains independent of these paths. Version 1.0.0 deliberately
does not execute learner code. Adding a runner without a resource-isolated
sandbox would create unacceptable host risk.

## Architecture and files

`frontend/` is a React and TypeScript application built with Vite. Its
`src/App.tsx` contains the learning workspace and accessible interactions;
`src/api.ts` defines the typed API boundary; and `src/styles.css` implements the
responsive visual system. The UI uses React text rendering rather than raw HTML
for learner and tutor content. `frontend/tests/` covers curriculum navigation,
language switching, tutoring, and study tasks.

`backend/` is a FastAPI service. `academy_api/app.py` defines validated HTTP
routes and security headers. `database.py` owns the independent SQLite schema,
seed curriculum, parameterized queries, progress, tasks, and settings.
`tutor.py` provides the offline guided tutor. `content.py` contains original
bilingual Academy seed material and does not copy CS50 problem-set solutions.
`academy_api/reused/` contains the small, audited set derived from Ringo. Every
file records the original path, source commit, author, and AI-assisted changes.

The root governance documents are part of the implementation. `ARCHITECTURE.md`
explains boundaries and design decisions. `ATTRIBUTIONS.md` and
`AI_ASSISTANCE.md` preserve provenance and academic transparency.
`MISSION_CONTROL.md`, `PROGRESS.md`, `TEST_RESULTS.md`, and
`RELEASE_CHECKLIST.md` provide durable checkpoints. The `docs/` directory adds
installation, usage, API, deployment, testing, security, reuse, video, and
professional-publication material.

SQLite was selected instead of an external database so a learner can start the
project without an account or paid service, and so tests can use a disposable
database. FastAPI and Pydantic make boundary validation explicit. React and
TypeScript make the bilingual interface and accessibility state predictable.
The server binds to `127.0.0.1:8765`, while Vite uses `127.0.0.1:4175`, avoiding
the active ports of the private Ringo installation. A future public deployment
must add authentication, per-user authorization, rate limits, TLS, and a new
security review; CORS alone is not authentication.

## Run locally

The release was tested with Python 3.12 and Node.js 24. For this package's
frontend test toolchain, use Node.js 22.12+ within the 22.x line, or Node.js 24.x.

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install --upgrade 'pip>=26.2'
./.venv/bin/python -m pip install -c backend/requirements.lock -e './backend[dev]'
cd frontend && npm ci && cd ..
RINGO_ACADEMY_DATABASE_PATH="$PWD/data/academy.db" \
  ./.venv/bin/python -m academy_api
```

In another terminal:

```bash
cd frontend
npm run dev
```

Open <http://127.0.0.1:4175>. Configuration examples are in `.env.example`.
No secret or paid API is required.

Optional voice setup and model sources are described in
[`docs/INSTALLATION.md`](docs/INSTALLATION.md#optional-offline-voice).

## Verification

```bash
cd backend && ../.venv/bin/python -m pytest
../.venv/bin/python -m ruff check academy_api tests
cd ../frontend && npm run lint && npm test && npm run build && npm audit
cd ../backend && ../.venv/bin/python -m pip_audit
```

At the current checkpoint, 17 backend tests and 7 frontend tests pass. The
production build succeeds; real browser flows for progress, tutoring, tasks,
language, and theme pass. Both dependency audits report zero known
vulnerabilities. See `TEST_RESULTS.md` and `docs/SECURITY_REPORT.md` for exact
scope and limitations.

## Academic integrity

CS50x permits external AI assistance for the final project only when the
essence remains the student's own and the assistance is cited in code comments.
This repository records reused Ringo components and Codex contributions
explicitly. The owner must review, understand, and be able to explain every
submitted component, record the final video personally, provide the real video
URL, confirm identity declarations, and approve submission. No CS50 exercise
solution or protected course content is included.

## Status

Version 1.0.0 is a working local MVP, not yet a public multi-user service. GitHub
publication, internet deployment, LinkedIn publication, and CS50 submission are
intentionally pending explicit owner approval.
