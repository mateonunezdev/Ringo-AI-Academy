# Mission control

Status: **local MVP verified; owner approvals pending**
Version target: **1.0.0**
Source protection baseline: `/home/adnuneza/Ringo` at commit
`76090800dd74a3f131f079374305b3141a2234b1`.

## Guardrails

- The commercial Ringo worktree is read-only for this mission.
- The Academy has an independent Git history, venv, dependencies, database, and ports.
- No unverified Ringo source, assets, secrets, or Git history may enter this repository.
- Student code is never executed on the host in version 1.0.0.
- Publication, LinkedIn posting, video upload, and CS50 submission require owner approval.

## Current phase

1. Environment and provenance audit — complete.
2. Reuse authorization and per-file provenance review — complete for the selected set.
3. Independent MVP implementation — complete.
4. Automated, browser, accessibility, security, and dependency verification — complete for local mode.
5. Owner review, video/identity details, publication, deployment, and academic submission — pending.

## Priority correction applied

The Academy is implemented as an independent educational derivative, not as a
blank reconstruction. Five small, owner-authored Ringo component families were
retained and adapted where their original logic fit the educational boundary.
Unverified, third-party, commercial, orchestration, system-control, and model
asset code remains excluded or explicitly pending. See `docs/REUSE_AUDIT.md`.
