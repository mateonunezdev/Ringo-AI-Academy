# Installation

## Requirements

- Python 3.11+
- Node.js 22.12+ within 22.x, or Node.js 24.x
- npm 10+

## Clean setup

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install --upgrade 'pip>=26.2'
./.venv/bin/python -m pip install -c backend/requirements.lock -e './backend[dev]'
cd frontend
npm ci
cd ..
```

Copy `.env.example` to `.env` only when changing defaults. Never commit `.env`.
Run these commands from the root of the local repository or the extracted
academic package. Start the API there with `./.venv/bin/python -m academy_api`
and start the web client in a second terminal from `frontend/` with `npm run dev`.
