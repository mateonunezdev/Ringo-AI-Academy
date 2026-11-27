# Test report — 2026-11-27

| Gate | Result |
| --- | --- |
| Backend pytest | 14 passed |
| Backend Ruff | Passed |
| Frontend Vitest | 4 passed |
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
Voice controls were present, but an audible or microphone-permission test was
not performed automatically. Mobile CSS exists; a dedicated device viewport
capture remains pending. A real full-page desktop capture was produced from the
running application and delivered with the local checkpoint.
