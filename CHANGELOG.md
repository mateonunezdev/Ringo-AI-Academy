# Changelog

## [2.0.0] - 2026-11-30

### Added

- Ten-day bilingual bootcamp with 28 canonical lessons, including a fully
  authored Day 1, plus long-term thematic paths and language labs.
- Rich lesson format: objectives, explanation, concepts, examples, notebook
  chunks, exercises with hints/outlines, quizzes with feedback, mistakes, tips,
  and review cards.
- Stable activity slugs and idempotent schema migrations that preserve existing
  SQLite progress.
- Adaptive review queue with SM-2-style intervals and quiz-attempt history.
- Lesson-aware guided tutor modes: explain, example, hint, and quiz.
- Timed bilingual logic/algorithm/SQL drills with attempts and graduated hints.
- Persistent mock exams with countdown, rubric, answer review, weak-topic
  remediation, retakes, and server-side timed-out recording.
- Isolated SQL fixtures and fixed canonical queries that validate joins,
  aggregates, subqueries, and the NULL trap without executing learner SQL.
- Notebook listen/pause/continue using the existing local reader.
- Optional, disabled-by-default Ringo HTTP adapter with honest fallback and a
  local mock-contract test double.
- Persisted language, theme, and selected track in the browser.

### Security

- No learner-code execution endpoint; exercises are prompts only.
- Public curriculum payload omits the quiz correct index.
- Adapter accepts only HTTP(S), sends no secrets/tools, times out, and falls
  back to local-guided.
- Voice reader text is origin-gated and bounded.

## [1.0.0] - Unreleased

### Added

- Independent FastAPI, SQLite, React, and TypeScript environment.
- Bilingual curriculum across eight programming tracks.
- Persistent progress, study tasks, tutor history, and voice preferences.
- Offline guided tutor and optional browser voice interaction.
- Responsive light/dark interface and keyboard-visible focus.
- Selective, attributed reuse of five owner-authored Ringo components.
- Unit, integration, build, browser, security, and dependency verification.

### Security

- Loopback-only default ports 8765 and 4175.
- Parameterized SQLite operations and bounded request models.
- No arbitrary code execution.
- Vitest upgraded to 5.1.2 and pytest to 9.2.0 after audit findings.
