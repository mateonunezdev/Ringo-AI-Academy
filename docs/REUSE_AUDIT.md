# Ringo reuse audit

## Method

The private repository was inspected read-only at commit
`76090800dd74a3f131f079374305b3141a2234b1`. OpenCode had an active dirty
worktree, so only committed `HEAD` content was eligible. Git shortlog identified
152 commits by Mateo Daniel Núñez and a small number of automation identities.
Across the six exact source paths supporting the five selected component
families, Git history returned 9 commits, all under Mateo Daniel Núñez's author
identity. This verifies repository provenance; the owner's explicit instruction
in this mission supplies the reuse authorization.

## Classification

| Component family | Decision | Reason |
| --- | --- | --- |
| Provider base contracts | Sanitized reuse | Generic, owner-authored, key hidden from repr |
| Conversation domain | Sanitized reuse | Useful history logic; private path/file store removed |
| Voice preferences | Sanitized reuse | Validation and prosody retained; private model path removed |
| Voice style audit | Sanitized reuse | Model-free generic policy; owner wording generalized |
| FTS5 search | Sanitized reuse | Parameterized read-only query; private index removed |
| Desktop UI | Pending/not reused | No current committed frontend source under inspected path |
| OpenAI/Anthropic/Google adapters | Pending | External terms and credential flows require separate review |
| Ringo Prime/native training | Commercial/private exclusion | Proprietary models and training architecture |
| Orchestration and multi-agent modules | Commercial/private exclusion | Explicitly excluded by mission scope |
| System/computer/browser tools | Incompatible/excluded | Excess authority for an educational public app |
| Business/accounting modules | Incompatible | Outside educational scope |
| Voice model binaries | License pending | Models/assets were not copied |

The lack of a public root license did not disqualify owner-authored code after
the owner granted permission. It did require per-file provenance rather than a
bulk repository copy.

## Exact selected sources

- `services/ringo-core/ringo_core/agent/providers/base.py`
- `services/ringo-core/ringo_core/conversation/manager.py`
- `services/ringo-core/ringo_core/voice/preferences.py`
- `services/ringo-core/ringo_core/voice/conversation_style.py`
- `services/ringo-core/ringo_core/brain/fts_memory.py`
- `services/ringo-core/ringo_core/providers/types.py` (reviewed as supporting context)

Each adapted Academy module identifies its source path, immutable commit,
author, and AI-assisted changes in its module docstring. The Academy does not
import from, write to, or require the private Ringo checkout at runtime.

## Design provenance clarification

The owner states that the Academy interface is his own design based on Ringo.
The original committed Ringo snapshot includes FRONTEND_REDESIGN_PLAN.md
(history: 540a075, 2026-11-10, Mateo Daniel Núñez). It documents a pre-existing
visual and interaction design direction. This supports the existence of earlier
Ringo design work, but does not by itself prove the Academy-specific design
or React implementation was copied or personally authored. The earlier audit's
desktop UI classification concerns source-code reuse, not ownership of the
product concept or design direction. See AI_ASSISTANCE.md for the owner's
clarification and the separately recorded implementation assistance.
