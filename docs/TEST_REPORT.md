# Test report — 2026-11-27

| Gate | Result |
| --- | --- |
| Backend pytest | 17 passed |
| Backend Ruff | Passed |
| Frontend Vitest | 7 passed |
| Frontend ESLint | Passed |
| TypeScript + Vite production build | Passed |
| Browser console | 0 errors/warnings |
| Complete activity and persistence | Passed, 0% → 6% |
| Tutor response/history | Passed |
| Study task persistence | Passed |
| English/Spanish switching | Passed |
| Light/dark rendering | Passed |
| `npm audit` | 0 vulnerabilities |
| `pip-audit` | 0 known vulnerabilities |

The browser checks were performed against real services on ports 4175 and 8765.
The working Codex preview reloaded and returned a Spanish tutor reply. Captures
at 390 × 844 and 768 × 1024 showed no horizontal overflow.

The owner confirmed hearing the former Speech Dispatcher reader, with
choppy delivery. Remote measured full-scale peaks. The new Piper WAVs for
two complete tutor replies lasted 6.81 s in Spanish and 7.92 s in English.
Their sample peaks were 22,936 of 32,768. The final Brave click through
PipeWire completed playback and measured a peak of 23,070 with zero clipped
samples on the physical output monitor. The owner still needs to assess
the sound of the new voice.

Vosk transcribed Spanish and English through the real API. Brave also
recorded controlled synthetic signals routed to its capture stream. The
editable drafts showed `hola buenos días la casa es azul` and
`good morning the door is open`. The acoustic speaker-to-microphone
attempt returned an empty draft. Cancellation was tested in Brave and
no capture stream remained. The temporary test routing was removed and
no test audio was saved.

## Education 2.0 report — 2026-11-30

| Gate | Result |
| --- | --- |
| Backend pytest | 45 passed |
| Backend Ruff | Passed |
| Frontend Vitest | 13 passed |
| Frontend ESLint | Passed |
| TypeScript + Vite production build | Passed |
| Migration after E2E restore | Byte-identical restore (SHA-256 `f6815bf08d8ce3d975509d4c767afe5a8a323553c06a3a6610c17866a713d71b`); 1 progress row preserved; 44 activities; 27 tracks; schema version 3; 0 drill/exam attempts; `PRAGMA integrity_check` = ok; `PRAGMA foreign_key_check` empty |
| Day 1 content | 4 lessons, each with bilingual explanation, 3+ concepts, 2 examples, 3 notebook chunks, 2 exercises with hints, quiz feedback, mistakes, tips, and review cards |
| Browser: English/Spanish | Passed |
| Browser: hint and outline | Passed |
| Browser: quiz wrong and correct | Passed; completion persisted |
| Browser: notebook listen/pause/continue | Passed; local Piper WAV returned and pause interrupted playback |
| Voice round trip | Passed; Piper Spanish/English WAVs transcribed by Vosk (Spanish and English exact for clear phrases; a run-together Spanish phrase was a near-match) |
| Browser: tutor hint mode | Passed; label remains "scripted, not an LLM" |
| Browser: adaptive review | Passed; due item removed after "I remembered it" |
| Browser: timed drill | Passed; 90-second timer, correct drill, and graduated hint after a wrong attempt |
| Browser: mock exam | Passed; 12-question family exam returned 33% (4/12), rubric (logic 3/3, algorithms 1/4, SQL 0/5), review, and SQL/algorithm weak-topic remediation; retake created a new attempt with a fresh timer |
| Drill/exam persistence | Passed; the drill row and both exam attempts (one submitted, one open retake) were read back from SQLite before restore |
| SQL fixtures | Passed; seven fixed joins/aggregations/subqueries run against an isolated in-memory fixture database |
| Optional Ringo adapter | Disabled by default; mock-contract tests cover the enabled path, a real local HTTP double, malformed responses, credential rejection, and fallback; no live endpoint configured |
| Mobile layout | Passed at 390 × 844 with a bounded route panel |
| Optional Ringo adapter | Disabled by default; mock-contract tests cover enabled path, credential rejection, and fallback; no live endpoint configured |
| `npm audit` | 0 vulnerabilities |
| `pip-audit` | 0 known vulnerabilities; local editable package skipped |
| Host code execution | No runner endpoint |

Browser testing used the real local services on ports 4175 and 8765. The
pre-E2E database was backed up, and after the drill/exam/retake checks the
original file was restored byte-for-byte and verified: identical SHA-256,
integrity ok, empty foreign-key check, one existing progress row, zero
drill/exam attempts, and both services responding. The Academy never executed
learner-submitted code or SQL; only fixed fixture queries were run in tests.
