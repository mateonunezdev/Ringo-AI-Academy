# Test report — 2026-11-27

| Gate | Result |
| --- | --- |
| Backend pytest | 15 passed |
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

The baseline PipeWire monitor was silent. In Brave, synthesis had zero voices
for es-ES. Clicking the reader invoked Speech Dispatcher and produced
−21.07 dBFS RMS on the output monitor. A known English tutor reply sent
through the real API route produced HTTP 204 and −18.25 dBFS RMS. These are
digital output measurements. Physical speaker audibility was not verified.
Brave reported microphone permission granted and local recognition
`unavailable` for en-US and es-ES. No real transcript was produced. No
microphone stream was opened and the monitor samples were not saved.
