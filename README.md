# Ringo AI Academy

#### Video Demo: https://youtu.be/M0TeIDIUARk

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
Ringo AI Academy combines those activities in one calm learning workspace.
Education 2.0 adds a complete ten-day bootcamp, long-term thematic paths, and
language labs. The left side is a connected route through the bootcamp, the
long-term paths, and C, C++, Python, Rust, JavaScript, TypeScript, SQL, and
HTML/CSS. The center contains a rich lesson: objectives, bilingual explanation,
core ideas, worked examples, a notebook with explicit listen/pause/continue,
exercises with hints and outlines, a scored quiz with feedback, common mistakes,
tips, and review cards. The right side contains Ringo AI Tutor, adaptive review,
timed drills, mock exams, and a compact study plan. The interface switches between English and Spanish
and between light and dark themes without losing the current activity.

Day 1 is fully authored and usable without later lessons: variables, types, and
operators; logical thinking, pseudocode, and flowcharts; first C and Python
programs; and a trace/test practice lab. Days 2–7 cover functions and recursion,
control flow, structures, algorithms and Big O, first SQL, pointers and memory,
OOP, functional/async, databases, connectors and MCP, HTTP/REST/GraphQL/JSON and
webhooks, frontend/backend/auth, Git/debugging/testing/SOLID/patterns,
Linux/networking/security, AI/ML/LLMs, DevOps/cloud, and a capstone. Days 8–10
add logic/debugging mastery, timed algorithm and SQL drills, and a mock exam.
Long-term paths reuse the same canonical lessons through a path join table, so
completing a lesson once updates every path that contains it.

The web client persists completion and adaptive review through the API. The
backend scores quiz answers without returning the correct index in the
curriculum payload. A wrong answer makes a review item due immediately; a
correct answer or explicit recall extends the interval. The mastery lab adds
timed bilingual logic, algorithm, and SQL drills with graduated hints, plus
three mock exams with countdown, scoring rubric, answer review, weak-topic
remediation, and persistent retakes. The study plan shows locally saved tasks.

The tutor works without a commercial API. Its built-in guided mode is
lesson-aware, recognizes the current lesson, and responds with a concept,
example, hint, or quiz question. It is deterministic and is labelled
**"Guided practice · scripted, not an LLM"**; it does not pretend to be a remote
model. Messages are saved in the Academy's own SQLite database through the
adapted Ringo conversation model and reappear when the workspace reloads. An
optional HTTP adapter to a separately configured Ringo endpoint is disabled by
default, receives no secrets or tools, and falls back honestly; see
[`docs/EDUCATION_V2.md`](docs/EDUCATION_V2.md).

The optional offline voice setup uses Piper to generate a complete WAV for the
reply's language. Academy plays it once through PipeWire when available or
through the browser. Notebook chunks and tutor replies share the same reader.
Dictation requires explicit activation and browser microphone permission.
Academy stops the microphone on cancel, page exit or after 15 seconds. Vosk
transcribes on this computer in the selected interface language. Audio is
processed in memory. The transcript is an editable draft until the student
sends it. Text always remains available. Version 2.0.0 deliberately does not
execute learner code. Adding a runner without a resource-isolated sandbox would
create unacceptable host risk.

## Architecture and files

`frontend/` is a React and TypeScript application built with Vite. Its
`src/App.tsx` contains the learning workspace and accessible interactions;
`src/api.ts` defines the typed API boundary; and `src/styles.css` implements the
responsive visual system. The UI uses React text rendering rather than raw HTML
for learner and tutor content. `frontend/tests/` covers curriculum navigation,
language switching, tutoring, and study tasks.

`backend/` is a FastAPI service. `academy_api/app.py` defines validated HTTP
routes and security headers. `database.py` owns the independent SQLite schema,
idempotent Education 2.0 migrations, seed curriculum, parameterized queries,
progress, adaptive review, drills, exams, tasks, and settings.
`academy_api/curriculum/` contains the bilingual lesson data, path graph, drill
bank, and mock-exam templates. `tutor.py` provides the
lesson-aware guided tutor and the disabled-by-default HTTP adapter. The legacy
`content.py` seed remains for the original starter activities and does not copy
CS50 problem-set solutions. `academy_api/reused/` contains the small, audited set
derived from Ringo. Every file records the original path, source commit, author,
and AI-assisted changes.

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

At the current checkpoint, 45 backend tests and 13 frontend tests pass. The
production build succeeds; browser validation covered the rich Day 1 lesson,
English/Spanish switch, hint and outline reveal, quiz feedback, notebook
listen/pause/continue, tutor hint, adaptive review, timed drills, mock exams
with review and retakes, and mobile layout. Both dependency audits report zero
known vulnerabilities. See `TEST_RESULTS.md` and `docs/SECURITY_REPORT.md` for
exact scope and limitations.

## Academic integrity

CS50x permits external AI assistance for the final project only when the
essence remains the student's own and the assistance is cited in code comments.
Mateo Núñez is the project owner and identifies himself as the creator of Ringo
and its educational edition, the interface designer, and the personal author
of the Python, SQL and JavaScript implementation. His declared contribution
and the separate recorded Codex implementation assistance are documented in
AI_ASSISTANCE.md and ATTRIBUTIONS.md. AI assisted with the voice implementation
and produced the owner-approved animated demo and synthetic narration.
The unlisted demo URL and official form receipt are recorded; code submission
and academic eligibility are not yet confirmed. No CS50 exercise
solution or protected course content is included.

## Status

Version 2.0.0 is a working local MVP, not yet a public multi-user service. GitHub
publication, internet deployment, LinkedIn publication, and CS50 submission are
intentionally pending explicit owner approval.
