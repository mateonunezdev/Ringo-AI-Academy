# Test report — 2026-11-27

| Gate | Result |
| --- | --- |
| Backend pytest | 14 passed |
| Backend Ruff | Passed |
| Frontend Vitest | 5 passed |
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
at 390 × 844 and 768 × 1024 showed no horizontal overflow. The browser accepted
the speech synthesis action without a console error. Audible output and
microphone transcription were not verified.
