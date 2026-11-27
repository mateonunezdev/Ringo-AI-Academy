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

## Optional offline voice

Use the Linux desktop's existing Piper CLI if available. The verified version
was 1.8.0. Install Vosk in Academy's own environment and fetch the four model
artifacts with checked hashes.

```bash
./.venv/bin/python -m pip install -e './backend[voice]'
bash scripts/setup_voice_models.sh
```

If Piper is absent, an optional install into the Academy environment is
`./.venv/bin/python -m pip install 'piper-tts==1.8.0'`. Start the API with
`PATH="$PWD/.venv/bin:$PATH" ./.venv/bin/python -m academy_api` so that it finds
this isolated CLI. The models total about 170 MB to download on a fresh setup
and stay in ignored `data/voice/`. Browser use requires loopback and microphone
permission. There is no model download or external audio request at runtime.
