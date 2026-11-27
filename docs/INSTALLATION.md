# Installation

## Requirements

- Python 3.11+
- Node.js 20+
- npm 10+

## Clean setup

```bash
git clone <repository-url> Ringo-AI-Academy
cd Ringo-AI-Academy
python3 -m venv .venv
./.venv/bin/python -m pip install -e './backend[dev]'
cd frontend
npm ci
cd ..
```

Copy `.env.example` to `.env` only when changing defaults. Never commit `.env`.
Start the API from `backend/` with `../.venv/bin/python -m academy_api` and the
web client from `frontend/` with `npm run dev`.
