# Attributions

## Project creator and design credit

Mateo Núñez identifies himself as the creator of Ringo and its educational
edition, the designer of the interface, and the author of its Python, SQL
and JavaScript implementation. He acknowledges AI assistance with branch
separation, voice work and the demonstration video. This is his stated
contribution; the separate implementation record and code-level AI credits
are retained in AI_ASSISTANCE.md and the source files.

## Pre-existing Ringo components

The owner explicitly authorized selective reuse of code authored by Mateo
Daniel Núñez. At source snapshot
`76090800dd74a3f131f079374305b3141a2234b1`, Git records the relevant commits
under Mateo Daniel Núñez's identity. Those records document provenance.
The owner has explicitly confirmed personal authorship of the original Ringo
code. The five source paths below were independently located at the cited
commit. Credit for the original components belongs to the Ringo creator as
declared by the owner; adaptation and integration assistance is separately
credited. Adapted copies retain file-level notices. This does not establish
authorship of every Academy-specific addition.

| Academy file | Ringo source | Use in v1.0.0 |
| --- | --- | --- |
| `reused/provider_base.py` | `services/ringo-core/ringo_core/agent/providers/base.py` | Standalone contract tests. Tutor uses deterministic built-in replies. |
| `reused/conversation.py` | `services/ringo-core/ringo_core/conversation/manager.py` | Live tutor message history, persisted in Academy SQLite. |
| `reused/conversation_style.py` | `services/ringo-core/ringo_core/voice/conversation_style.py` | Standalone checks covered by tests. |
| `reused/voice_preferences.py` | `services/ringo-core/ringo_core/voice/preferences.py` | Live API preference validation and storage. Playback and dictation are independent. |
| `reused/fts_memory.py` | `services/ringo-core/ringo_core/brain/fts_memory.py` | Standalone search tests. No search endpoint or interface. |

No Git history, private data, models, credentials, assets, commercial
orchestration, autonomous agents, Ringo Prime code, training code, or system
tools were copied.

The Spanish Piper model from the authorized snapshot matched the public
CarlFM voice hash. The English LJSpeech model came from the public Piper
collection. Their model cards identify public-domain datasets. The small
Vosk English and Spanish models are Apache-2.0 per the official Vosk list.
Piper runs as a separately installed GPL-3.0-or-later CLI. No model files
or voice executables are bundled in the submission. Academy's Vosk code
adapts the result/final-result pattern of the snapshot's Vosk adapter,
without importing Ringo or using its runtime.

- [CarlFM model card](https://huggingface.co/rhasspy/piper-voices/blob/main/es/es_ES/carlfm/x_low/MODEL_CARD)
- [LJSpeech model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/ljspeech/medium/MODEL_CARD)
- [Official Vosk models](https://alphacephei.com/vosk/models)
- [Piper CLI](https://pypi.org/project/piper-tts/1.8.0/)

## Third-party packages

Runtime libraries include React, FastAPI, Pydantic, Uvicorn, HTTPX, Lucide,
Fraunces, and Manrope. Their package metadata and licenses remain in the npm and
Python distributions. Before public release, generate and review a complete
software bill of materials and license report against the locked versions.

CS50 and Harvard names are used only to describe the academic context. This
project is not endorsed by Harvard University and uses no Harvard logo.
