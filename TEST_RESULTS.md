# Test results

Checkpoint date: 2026-11-30

| Gate | Result | Evidence |
| --- | --- | --- |
| Backend API/domain | Pass | 45 pytest tests, including migration, stable slugs, quiz feedback, adaptive review, tutor modes, voice reader, adapter fallback, a local mock HTTP contract, isolated SQL fixtures, drills, exams, timed-out scoring, and ten-day curriculum |
| Python lint | Pass | Ruff: all checks passed |
| Frontend behavior | Pass | 13 Vitest tests, including rich Day 1 content, Spanish switch, hints/outlines, quiz feedback, notebook pause/continue, tutor modes, review, timed drills, mock exams, countdown auto-submit, and speech fallback |
| Frontend lint | Pass | ESLint flat configuration |
| Production bundle | Pass | Vite 6.4.6 build; 1,590 modules transformed |
| Database migration | Pass | Restored the pre-Education database, started the app, and migrated directly to version 3: `PRAGMA integrity_check` = ok; 1 progress row preserved; 44 activities; 27 tracks; 0 drill attempts; 0 exam attempts. After this session's E2E, the exact pre-E2E file was restored (SHA-256 `f6815bf0…d713d71b`, identical before and after) and re-verified with `integrity_check` = ok, `foreign_key_check` empty, schema version 3, one progress row, and zero drill/exam attempts. |
| Browser flows | Pass | Brave/Playwright: rich Day 1, English/Spanish, hint, quiz wrong/correct, notebook pause/continue, tutor hint, adaptive review, timed drill with graduated hint, mock exam 33% review/weak topics, mobile layout |
| Drill/exam persistence | Pass | Drill attempt and mock-exam attempt rows persisted; history showed a 100% attempt; a retake created a second attempt; a family exam returned a 33% result with a rubric, per-question review, and weak-topic remediation |
| Voice output/input | Pass | Local Piper generated Spanish and English WAVs (HTTP 200); the PCM was transcribed by local Vosk. Spanish: “buenos días la casa es azul” (exact); English: “good morning the door is open” (exact). A run-together phrase (“hola mundo la casa es azul”) produced a near-match (“casarse” for “casa es”), showing small-model word-boundary sensitivity. Notebook pause/continue interrupted playback in the browser, and stopping the tutor reader returned control and status. |
| Long-text reader | Pass | `POST /api/voice/read` returned 200 with a 108,332-byte mono 16 kHz WAV for a Spanish notebook chunk |
| JavaScript dependencies | Pass | `npm audit`: 0 vulnerabilities |
| Python dependencies | Pass | `pip-audit`: no known vulnerabilities; the local editable package is skipped because it is not on PyPI |
| Ringo isolation | Pass | no runtime import, symlink, or filesystem dependency on the private repository; optional adapter disabled by default |
| Optional Ringo adapter | Blocked without configuration | mock-contract tests cover enabled, credential rejection, and fallback; no live private endpoint was configured or contacted |
| Host code execution | Not exposed | no code runner endpoint; drills/exams score predefined options only |

The tests use a disposable SQLite database. This session's browser validation ran
against the real local services; the pre-E2E database was backed up first, then
restored byte-for-byte afterwards and verified: identical SHA-256, integrity ok,
empty foreign-key check, one existing progress row, and 0 drill/exam attempts.
Both real services on ports 8765 and 4175 are responding. The only earlier
browser console error was a missing `/favicon.ico`, which now has an SVG icon.

The security result applies only to the documented loopback deployment. Public
deployment remains blocked on authentication, per-user authorization, rate
limits, TLS, production headers/CSP, privacy review, and a new security scan.
