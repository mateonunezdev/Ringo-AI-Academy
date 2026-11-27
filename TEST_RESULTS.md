# Test results

Checkpoint date: 2026-11-27

| Gate | Result | Evidence |
| --- | --- | --- |
| Backend API/domain | Pass | 15 pytest tests |
| Python lint | Pass | Ruff: all checks passed |
| Frontend behavior | Pass | 7 Vitest tests, including persisted history and speech fallback |
| Frontend lint | Pass | ESLint flat configuration |
| Production bundle | Pass | Vite 6.4.6 build |
| Browser flows | Pass | completion, persistence, tutor, tasks, language, light/dark |
| JavaScript dependencies | Pass | `npm audit`: 0 vulnerabilities / 321 dependencies |
| Python dependencies | Pass | `pip-audit`: no known vulnerabilities |
| Source security | Pass for local mode | Standard scan: 0 reportable findings |
| Ringo isolation | Pass | no runtime import/path to the private repository |
| Local reader output | Signal measured | Spanish in Brave and English through the real API path |
| Dictation | Unavailable on tested browser | Brave had permission but no on-device recognizer for en-US or es-ES |

The tests use a disposable SQLite database. The manually inspected browser
session used the real API and persisted one completion, one tutor exchange, and
one study task. The application produced no browser console errors or warnings
during those flows.

The security result applies only to the documented loopback deployment. Public
deployment remains blocked on authentication, per-user authorization, rate
limits, TLS, production headers/CSP, privacy review, and a new security scan.
