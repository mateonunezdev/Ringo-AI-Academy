# Attributions

## Owner-authored Ringo components

The owner explicitly authorized selective reuse of code authored by Mateo
Daniel Núñez. Git history at source snapshot
`76090800dd74a3f131f079374305b3141a2234b1` showed the selected files were
authored only by Mateo Daniel Núñez. Adapted copies retain file-level notices.

| Academy file | Ringo source | Treatment |
| --- | --- | --- |
| `reused/provider_base.py` | `agent/providers/base.py` | Sanitized and reused |
| `reused/conversation.py` | `conversation/manager.py` | Persistence adapted |
| `reused/conversation_style.py` | `voice/conversation_style.py` | Product wording adapted |
| `reused/voice_preferences.py` | `voice/preferences.py` | Private paths removed |
| `reused/fts_memory.py` | `brain/fts_memory.py` | Reused with safer token handling |

No Git history, private data, models, credentials, assets, commercial
orchestration, autonomous agents, Ringo Prime code, training code, or system
tools were copied.

## Third-party packages

Runtime libraries include React, FastAPI, Pydantic, Uvicorn, HTTPX, Lucide,
Fraunces, and Manrope. Their package metadata and licenses remain in the npm and
Python distributions. Before public release, generate and review a complete
software bill of materials and license report against the locked versions.

CS50 and Harvard names are used only to describe the academic context. This
project is not endorsed by Harvard University and uses no Harvard logo.
