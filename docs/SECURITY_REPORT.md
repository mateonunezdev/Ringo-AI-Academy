# Security report — 2026-11-27

## Result

The Standard Codex Security scan completed with zero reportable source
vulnerabilities for the supported loopback-only mode. It reviewed five threat
surfaces: API boundaries, SQLite persistence, frontend rendering/voice,
secrets/private Ringo exposure, and dependency configuration.

The scan report is stored locally at:

`/home/adnuneza/.codex/state/plugins/codex-security/scans/Ringo-AI-Academy/unversioned_20261127T181153Z_1f9g8a61/report.md`

Manual credential-pattern search found no secrets. SQL values are parameterized,
request bodies are bounded, React uses text rendering, and learner code is not
executed. The running source has no dependency on the private Ringo repository.

## Dependency remediation

The first online audit identified vulnerable development-only Vitest and pytest
versions. Vitest was upgraded from 2.1.9 to 5.1.2 and pytest from 8.4.2 to 9.2.0.
After remediation:

- `npm audit`: 0 vulnerabilities across 321 dependencies.
- `pip-audit`: no known vulnerabilities.

## Publication blocker

The API is not authenticated. Binding to `127.0.0.1` makes that appropriate for
the current local MVP. Any internet deployment must add authentication,
per-user authorization, rate limits, TLS, production CSP/headers, privacy
controls, and a new security review.

## Education 2.0 delta — 2026-11-30

Education 2.0 adds no host code execution. Quiz answers are text compared on
the server; they are not evaluated as code. Curriculum JSON is returned as data
and rendered as text by React. The quiz's correct index is removed from the
public curriculum payload. Quiz attempts and review schedules are parameterized
SQLite writes.

The optional Ringo HTTP adapter is disabled by default. When enabled it accepts
only `http://` or `https://`, sends a bounded JSON payload, has a timeout, and
falls back to `local-guided` on any error. It receives no secrets, filesystem
paths, tool definitions, or shell access. It does not import or read the private
Ringo repository. The notebook reader route is origin-gated and bounded to
4,000 characters.

Timed drills and mock exams add only bounded multiple-choice submissions. The
public drill/exam payload omits correct answers, hints, and explanations; the
server scores the selected text and persists attempts in parameterized SQLite
writes. Mock exams store an expiry timestamp and mark late submissions as
`timed_out`. No learner code or SQL is executed. The question bank is static
data, and the UI never receives a host execution tool.

The existing limitations still apply: loopback-only, no accounts, no rate
limiting, and no public deployment. A new security review is required before
any public deployment or before enabling the adapter against an untrusted
endpoint.
