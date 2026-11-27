# Capability inventory and routing record

## Runtime discovery

The mission began with a capability inventory rather than a generic build
procedure. The runtime confirmed Git, Python, Node.js, npm, pnpm, Bun, Docker,
LibreOffice, Pandoc, ripgrep, and jq. It also exposed specialized capabilities
for frontend and product design, backend and database engineering, security,
testing, release verification, documents, PDFs, spreadsheets, presentations,
web research, image generation, and connected applications.

The optional `codex plugin list` inventory command timed out and was not treated
as evidence of plugin availability. Capability selection instead used the
runtime-provided catalog and direct executable checks.

## Routing record

| Field | Record |
| --- | --- |
| CAPABILITY_CONSIDERED | Capability router, frontend design, backend, database, code security, TDD, security scan, release verification |
| CAPABILITY_SELECTED | Capability router; frontend design; backend/database; code security; test-driven development; Standard security scan |
| CAPABILITY_ACTUALLY_INVOKED | Inventory script, authoritative skill instructions, local test/build/audit tools, Codex Security scan, browser verification |
| SKIPPED | Media-generation and office-artifact capabilities because the MVP required executable software and text documentation, not generated media |
| EXTERNAL_ACTIONS_WITHHELD | GitHub push, hosting deployment, video upload, LinkedIn post, and CS50 submission pending owner approval |

The smallest useful set was selected. No capability was allowed to broaden the
mission into private Ringo internals, secrets, commercial models, publication,
or academic submission.
