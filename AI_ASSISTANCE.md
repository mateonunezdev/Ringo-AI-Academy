# AI assistance disclosure

## Creator and personal contribution — owner clarification, 2026-11-27

Mateo Núñez is the project owner and creator of the original Ringo ecosystem,
according to his declaration. He states that he created the educational
branch, chose and designed its interface based on Ringo, and personally
implemented the project's Python, SQL and JavaScript code and its core
functionality. He describes his work as the majority of the academic project.

He acknowledges AI assistance with extracting and separating the educational
edition, voice correction and configuration, and production of the animated
demonstration video, including synthetic narration. The voice implementation
uses existing Piper and Vosk models; training a new model is not established
by the available evidence.

This clarification credits the owner's claimed design and implementation
contributions separately from the technical implementation history below.
It does not claim that Codex owns Ringo, nor does it establish a numerical
authorship percentage or independently resolve conflicting accounts.

## Recorded implementation assistance

The pre-existing Ringo code is credited to its creator, Mateo Núñez,
as confirmed by the owner and supported by the recorded source provenance
in `ATTRIBUTIONS.md`. Codex assistance with adaptations is not a claim
of authorship of those original components. Codex drafted the new Academy frontend, FastAPI routes,
SQLite integration, deterministic tutor, bilingual seed, tests, and local
packaging. Codex also adapted the five retained components, verified the
application, and drafted the documentation. The original logic and the
specific adaptations are credited in the retained modules.

Codex authored browser capture and playback, local Vosk/Piper integration,
the previous Speech Dispatcher fallback, and the voice tests and measurements.
The Ringo preference model remains in use for the settings API. The Vosk
processing pattern was adapted from the cited Ringo snapshot.

On 2026-11-27 the owner confirmed their personal academic contribution and
stated that they developed the code themselves, describing Codex assistance
as separating/adapting the Ringo Academy branch and implementing voice.
This is the owner's declaration, recorded separately from the implementation log.
The documented Codex contributions above remain part of the record. Before
submission, identify the files or portions of the frontend, routes, SQLite,
tutor, and original content that actually predate this Academy implementation,
and which portions were newly drafted with Codex.

Files containing substantive assisted code include a direct comment where that
context is academically material, especially `backend/academy_api/content.py`
and every file under `backend/academy_api/reused/`. This document provides the
repository-level disclosure; it does not replace the code comments required by
the current CS50 final-project instructions.

The project owner remains responsible for reviewing, understanding, modifying,
and explaining the submitted work. Before submission, the owner should add any
personal implementation notes, confirm which design and code contributions are
their own, and ensure the repository accurately represents the role of AI.

No claim is made that Codex is a collaborator or course participant. It is a
development aid used under the final-project-specific CS50x 2026 allowance.

## Owner confirmation — 2026-11-27

The owner states that they personally developed Ringo, the branch and the
majority of the academic work, and describes Codex as assisting with branch
separation/adaptation and voice correction. This is the owner’s declaration,
not independent verification of every file’s authorship. The implementation
record above, including Codex contributions beyond voice, is retained.
The owner also approved the narrated video review. The academic eligibility
question remains open until the contribution record is reconciled.

## Provenance recheck — 2026-11-27

The owner reiterates that they developed Ringo and the Academy code and
that they consider the majority of the academic work their own. They describe
Codex assistance as branch separation/adaptation and voice correction.
This account is recorded explicitly. Codex is not credited as author of the
original Ringo ecosystem or as a human collaborator.

Read-only comparison with original Ringo commit 7609080 confirms the source
paths of five adapted component families listed in ATTRIBUTIONS.md. The
Academy initial checkpoint 786fbe3 already contains the new UI, API, SQLite,
guided tutor and bilingual content. Its contemporary assistance disclosure
mentions clean-room implementation and integration. Subsequent code comments
attribute drafts of those modules to Codex. The Academy Git history alone
cannot establish who wrote each line, and neither line similarities nor
commit author identity establish a percentage of personal authorship.
No verified earlier source for the complete Academy-specific UI, API, schema,
tutor or curriculum was identified by this limited comparison. This does not
exclude separately stored or uncommitted owner-authored work.

The historical contribution record is retained rather than silently rewritten.
If there is earlier owner-authored source, it can be compared to the Academy
implementation and the corresponding attributions corrected with evidence.
The owner must assess the course's own-work requirement against this record.

## Education 2.0 implementation assistance — 2026-11-30

Codex drafted the Education 2.0 schema migration, curriculum data and builder,
adaptive-review logic, lesson-aware tutor modes, optional Ringo HTTP adapter,
API routes, React lesson/tutor/review components, styles, tests, and
documentation. The bilingual lesson prose was drafted with AI assistance and
requires owner review for accuracy, tone, and academic fit. The implementation
is additive: existing content, the original CS50 snapshot under `project/`, and
existing progress rows were preserved. No private Ringo files were read or
modified by this work. The owner remains responsible for reviewing, correcting,
and explaining the submitted work.

Phase 2 added the ten-day bootcamp lessons for logic/debugging and algorithm/SQL
mastery, the bilingual drill bank, mock-exam templates, drill/exam persistence
and scoring, the timed drill/exam UI, and the associated tests and documentation.
The drill and exam content was drafted with AI assistance and must be reviewed
for correctness and level by the owner before use as a family-administered exam.
