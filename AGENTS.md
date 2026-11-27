# Ringo AI Academy development policy

This repository is independent from `/home/adnuneza/Ringo`. Never write to,
run, stop, reset, stash, or reconfigure that private repository or its services.

- Use ports 4175 for the web client and 8765 for the API.
- Keep all runtime data under this repository's ignored `data/` directory.
- Do not add runtime imports, symlinks, or filesystem dependencies to Ringo.
- Reused owner-authored components live under `backend/academy_api/reused/` and
  must retain source commit, original author, and adaptation notices.
- Do not add commercial orchestration, autonomous-agent, training, system-tool,
  or Ringo Prime components.
- Use tests before behavior changes; run backend tests, frontend tests, build,
  Ruff, `npm audit`, and `pip-audit` before a release checkpoint.
- Never execute learner-submitted code on the host.
- Public deployment, GitHub publication, LinkedIn posting, video upload, and
  CS50 submission require explicit owner approval.
