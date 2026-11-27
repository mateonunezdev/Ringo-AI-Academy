# Attributions

## Pre-existing Ringo components

The owner explicitly authorized selective reuse of code authored by Mateo
Daniel Núñez. At source snapshot
`76090800dd74a3f131f079374305b3141a2234b1`, Git records the relevant commits
under Mateo Daniel Núñez's identity. Those records document provenance.
Confirm personal authorship and the extent of each contribution before
submission. Adapted copies retain file-level notices.

| Academy file | Ringo source | Use in v1.0.0 |
| --- | --- | --- |
| `reused/provider_base.py` | `agent/providers/base.py` | Standalone contract tests. Tutor uses deterministic built-in replies. |
| `reused/conversation.py` | `conversation/manager.py` | Live tutor message history, persisted in Academy SQLite. |
| `reused/conversation_style.py` | `voice/conversation_style.py` | Standalone checks covered by tests. |
| `reused/voice_preferences.py` | `voice/preferences.py` | Live API preference validation and storage. Playback and dictation are independent. |
| `reused/fts_memory.py` | `brain/fts_memory.py` | Standalone search tests. No search endpoint or interface. |

No Git history, private data, models, credentials, assets, commercial
orchestration, autonomous agents, Ringo Prime code, training code, or system
tools were copied.

The desktop fallback invokes the system's Speech Dispatcher and eSpeak NG
installation. Academy does not bundle those programs or their voice assets.
The Ringo eSpeak, Flite and faster-whisper adapters were reviewed from the
committed snapshot. Their original binaries, models, or private adapter
interfaces are not dependencies of Academy.

## Third-party packages

Runtime libraries include React, FastAPI, Pydantic, Uvicorn, HTTPX, Lucide,
Fraunces, and Manrope. Their package metadata and licenses remain in the npm and
Python distributions. Before public release, generate and review a complete
software bill of materials and license report against the locked versions.

CS50 and Harvard names are used only to describe the academic context. This
project is not endorsed by Harvard University and uses no Harvard logo.
