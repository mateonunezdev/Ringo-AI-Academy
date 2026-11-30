# Ringo AI Education 2.0

## Scope

Education 2.0 is an additive upgrade inside this repository. It does not import,
read, write, start, stop, or reconfigure `/home/adnuneza/Ringo`. The original
CS50 submission snapshot under `project/` is untouched. Existing SQLite rows and
progress are migrated in place.

## Curriculum

The API exposes three kinds of learning paths:

| Mode | Purpose |
| --- | --- |
| `bootcamp` | Ten sequential days with 28 fully authored lessons. |
| `track` | Long-term thematic routes that reuse the same lessons and progress. |
| `lab` | Language-focused labs, including the original eight starter tracks. |

Every lesson carries a stable slug, an estimated duration, and bilingual content:

- objectives, explanation, and key concepts;
- two or more worked examples with code and commentary;
- notebook chunks designed for read-aloud dictation with explicit
  **Listen**, **Pause**, and **Continue** controls;
- practical exercises with a hint and a solution outline;
- a quiz whose feedback is evaluated by the API;
- common mistakes, tips, and review cards.

Day 1 is complete and intended to be usable without any later lesson:

1. `variables-types-operators`
2. `logical-thinking-pseudocode-flowcharts`
3. `first-programs-c-python`
4. `day-1-practice-lab`

Days 2–7 cover functions and scope, recursion, control flow, structures,
search/sort/Big O, first SQL, pointers and memory, OOP, functional/async,
databases, connectors/drivers/SDK/ORM/MCP, HTTP/REST/GraphQL/JSON/webhooks,
frontend/backend/auth, Git/debugging/testing/SOLID/patterns,
Linux/networking/security, AI/ML/LLMs, DevOps/cloud, and a capstone. Days 8–10
add truth tables and debugging mastery, timed complexity/search/sort/recursion
drills, SQL joins/GROUP BY/HAVING/subqueries, SQL debugging, and a mock exam.

Long-term tracks (`foundations`, `algorithms`, `systems`, `data`, `web`, `craft`,
`ai-cloud`, `capstone`, `exam-prep`) share the canonical lessons through
`activity_paths`. Completing a lesson once updates every path that contains it.

## Persistence and migration

The migration is idempotent and runs on application startup:

- `activities.slug` is the stable public identifier;
- new columns: `content_json`, `day`, `estimated_minutes`;
- new tables: `activity_paths`, `review_items`, `quiz_attempts`,
  `drill_attempts`, `exam_attempts`, `schema_migrations`;
- `schema_migrations` records version `3`;
- legacy activities keep their integer ids and `progress` rows. A legacy slug is
  assigned in place (`legacy-<track>-<position>`), so the old completion remains
  visible and valid.

The migration was verified against a copy of the existing `data/academy.db`:
one existing progress row remained attached to the same activity, 44 activities
and 27 tracks were present, and the Day 1 content loaded. Re-running
`initialize()` did not duplicate lessons or change their ids.

## Adaptive review

Completing a lesson schedules a review for the next day. A wrong quiz answer
makes the item due immediately and increases its lapse count. A correct quiz
answer or an explicit "I remembered it" extends the interval using a small
SM-2-style ease factor. The UI exposes a due queue and an upcoming list. Reviews
are a study aid, not a grade.

## Timed drills and mock exams

The mastery lab exposes three bilingual drill topics: logic, algorithms, and SQL.
A drill has a per-question time limit, options, a lesson link, and graduated
hints. The public drill payload omits the correct index, hints, and explanation.
After a wrong attempt, the API reveals the first hint; a second wrong attempt
reveals the second hint; a third attempt reveals the full explanation and the
correct option. Every attempt is stored in `drill_attempts`. Weak topics are
derived from at least two attempts with accuracy below 70%.

Three mock exams are available: a balanced family-readiness exam, a SQL mastery
exam, and an algorithm mastery exam. Starting an exam creates a persistent
`exam_attempts` row with an expiry timestamp. Submission scores each predefined
question, stores the answers and a per-question review, builds a section rubric,
identifies weak topics, and recommends remediation lesson slugs. Retakes create
new attempts. The UI shows a countdown and auto-submits when time runs out; the
server also records `timed_out` if a submission arrives late. No arbitrary
learner code or SQL is executed: drills and exams only score predefined options,
and the question bank is static bilingual data.

## Tutor honesty

The default tutor is `local-guided`. It is a deterministic, lesson-aware guide
that uses the current lesson's concepts, examples, hints, and quiz question. It
does not claim to be a language model. The interface says **"Guided practice ·
scripted, not an LLM"** and repeats that the guide is deterministic.

The tutor supports four explicit modes: explain, example, hint, and quiz. It
never reveals the quiz's correct option in quiz mode. Requests are saved through
the existing Academy conversation model.

## Optional Ringo HTTP adapter

The adapter is **disabled by default** and is not required for any feature.
When the owner explicitly configures it, the Academy sends a bounded JSON POST
to a separately running endpoint:

```bash
RINGO_ACADEMY_RINGO_ADAPTER_ENABLED=true
RINGO_ACADEMY_RINGO_ADAPTER_URL=http://127.0.0.1:9000/tutor
RINGO_ACADEMY_RINGO_ADAPTER_TIMEOUT=5
```

Request contract:

```json
{
  "message": "Explain variables",
  "language": "en",
  "level": "beginner",
  "mode": "hint",
  "lesson_slug": "variables-types-operators"
}
```

Response contract: `{"reply": "..."}`. Any HTTP error, invalid URL, empty reply,
or timeout falls back to `local-guided`. The adapter has no filesystem
dependency, no shell/tool execution, no autonomous loop, and receives no
secrets. Only `http://` and `https://` URLs with a hostname are accepted; URLs
containing credentials are rejected. If the endpoint is unavailable, the
Academy remains fully usable.

Compatibility note: `AGENTS.md` forbids runtime imports, symlinks, and
filesystem dependencies on the private Ringo checkout, autonomous/system tools,
and Ringo Prime components. This adapter does none of those things. It is a
generic, opt-in HTTP client to a separately configured endpoint. If the owner
later decides that any Ringo endpoint connection is out of scope, keep the
documented request/response contract above as the future interface and leave
`RINGO_ACADEMY_RINGO_ADAPTER_ENABLED=false`; no code change is required to
remain isolated.

## Safe practice

The Academy never executes learner-submitted code on the host. Exercises are
prompts with hints and solution outlines. There is no code runner endpoint, no
container execution path, and no claim that a code snippet was run. Learners
write code in their own editor and compare results with the outline.

SQL is handled the same way. Drills and exams score predefined options only.
The SQL lessons are backed by `curriculum/sql_fixtures.py`: a small schema and
seed dataset plus seven canonical joins, aggregates, and subqueries. The test
suite loads those fixtures into a private in-memory SQLite database and runs
only the fixed queries, so curriculum errors surface without exposing a query
runner or executing anything a learner typed.

## Voice

The existing local voice paths are reused:

- notebook chunks and tutor replies use the local Piper reader;
- the browser may receive a WAV and play it once, or the backend may use
  PipeWire with `output=host`;
- dictation remains explicit, consent-gated, bounded to 15 seconds, and
  interruptible; text remains available when any voice resource fails.

Collected audio is processed in memory. A transcript is an editable draft until
the learner sends it.

## Verification

```bash
cd backend
../.venv/bin/python -m pytest
../.venv/bin/python -m ruff check academy_api tests
cd ../frontend
npm test
npm run lint
npm run build
npm audit
cd ../backend
../.venv/bin/python -m pip_audit
```

Exact counts and limitations are recorded in `TEST_RESULTS.md`,
`docs/TEST_REPORT.md`, and `docs/KNOWN_LIMITATIONS.md`.
