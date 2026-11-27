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
