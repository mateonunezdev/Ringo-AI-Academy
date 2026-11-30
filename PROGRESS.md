# Progress

## Completed

- Created independent repository and Python virtual environment.
- Recorded Ringo source baseline without modifying it.
- Reserved frontend port 4175 and API port 8765 after checking live listeners.
- Verified current CS50x 2026 final-project and academic-honesty requirements.
- Audited the selected Ringo source paths. Git records attribute the
  relevant commits to Mateo Daniel Núñez. Personal authorship is for the owner
  to confirm before submission.
- Reused and adapted the authorized provider, conversation, voice-preference,
  voice-style, and FTS logic while preserving the Academy's isolation.
- Implemented the bilingual curriculum, persistence, tutor, task, dashboard,
  responsive UI, light/dark themes, and progressive browser voice controls.
- Verified 17 backend tests, 7 frontend tests, the production build, browser
  flows, Ruff, `npm audit`, `pip-audit`, and a Standard Codex Security scan.
- Remediated the initially detected Vitest and pytest advisories.

## Evidence

- Ringo baseline commit: `76090800dd74a3f131f079374305b3141a2234b1`.
- Active Ringo/OpenCode ports observed and avoided: 8000, 5678, 11434, 3306, 49374.
- Official CS50 final project page: <https://cs50.harvard.edu/x/project/>.
- Official CS50 academic honesty page: <https://cs50.harvard.edu/x/honesty/>.
- Selected Ringo source files: 9 commits, all attributed to Mateo Daniel Núñez.
- Codex Security scan: zero reportable findings for the supported loopback mode.
- Dependency audits after remediation: zero known vulnerabilities.

## Owner confirmations received

- On 2026-11-27 the owner listened to Piper and confirmed improved fluency.
- The owner confirmed their personal contribution; see AI_ASSISTANCE.md
  for the declaration and the outstanding reconciliation.

## Pending owner-controlled steps

- Reconcile the owner's confirmed authorship declaration with the recorded
  Codex implementation contributions before academic submission.
- Record and upload the final demo video, then replace the placeholder URL.
- Confirm CS50 identity declarations and authorize academic submission.
- Decide whether to authorize GitHub, deployment, and LinkedIn publication.
- If public deployment is approved, implement the production security controls
  listed in `SECURITY.md` and run a new deployment-specific review.

## Final delivery preparation — 2026-11-27

- The owner approved the English synthetic narration of the 94-second demo.
- The GitHub username was verified against the authenticated account and the
  edX name and username were verified on the account page.
- The owner authorized preparation and unlisted video upload, and reiterated
  personal authorship of Ringo and the majority of the academic work.
- The exact contribution discrepancy remains documented in AI_ASSISTANCE.md.
- No submission or external video URL is asserted until actually verified.

- On 2026-11-27, YouTube confirmed the unlisted video upload: https://youtu.be/M0TeIDIUARk.
- Final local video: 94 seconds, 1920x1080, H.264, stereo AAC, full decode passed.
- Fresh isolated browser dictation: Spanish exact phrase; English near-match.
- Identity fields were verified and added to the video. Academic submission remains pending.

- CS50's official final-project form confirmed receipt on 2026-11-27. The form is complete; source-code submission and gradebook confirmation remain pending.

- Submit50 3.2.3 installed in an isolated uv tool environment and version verified. No source-code submission was made during the provenance recheck.

## Education 2.0 checkpoint — 2026-11-30

- Added a 22-lesson bilingual bootcamp plus long-term paths and language labs.
  Day 1 is fully authored; every requested topic has a canonical lesson.
- Added stable activity slugs, idempotent schema migrations, an activity-path
  graph, adaptive review, quiz attempts, and localized quiz feedback.
- Migrated a copy of the existing database and the real local database without
  losing the existing progress row. Verified repeated initialization is stable.
- Added the rich lesson UI, notebook listen/pause/continue, lesson-aware tutor
  modes, review panel, and persisted language/theme selection.
- Added an optional Ringo HTTP adapter, disabled by default. It has no
  filesystem dependency, no tools, and no secrets; failures fall back to the
  guided tutor.
- Exercised the real UI in Brave through Playwright: English/Spanish, hint,
  outline, wrong and correct quiz feedback, notebook pause/continue, tutor hint,
  adaptive review, and mobile layout.
- Verification: 45 backend tests pass, 13 frontend tests pass, Ruff clean,
  production build succeeds. Dependency audits are recorded in
  `TEST_RESULTS.md`. No publishing, upload, or submission was performed.

## Phase 2 mastery checkpoint — 2026-11-30

- Extended the bootcamp to 10 days and 28 canonical lessons. Days 8–10 cover
  truth tables/debugging mastery, timed complexity/search/sort/recursion drills,
  SQL joins/GROUP BY/HAVING/subqueries, SQL debugging, and a mock exam.
- Added a bilingual drill bank and three mock exams. The public payload omits
  answers and hints; hints are revealed only after attempts. Attempts and exam
  retakes persist in SQLite with rubric, review, weak topics, and remediation.
- Added the timed drill and exam UI with countdown, auto-submit, scoring,
  answer review, weak-topic links, and retakes.
- Added isolated SQL fixtures: seven fixed joins/aggregations/subqueries run
  against an in-memory database in tests. No learner SQL or code is executed.
- The optional Ringo HTTP adapter remains disabled by default. Mock-contract
  tests cover the enabled path (including a real local HTTP double), malformed
  responses, credential rejection, and fallback. No live private endpoint was
  configured or contacted; this is documented as a blocker.
- Final verification: 45 backend tests and 13 frontend tests pass; Ruff, ESLint,
  Vite build, `npm audit` (0), and `pip-audit` (0 known; local package skipped)
  pass. Browser E2E produced a 33% mock exam with rubric/review/weak topics and
  a persisted retake. The pre-E2E database was restored byte-for-byte
  (SHA-256 `f6815bf0…d713d71b`) with integrity ok and zero drill/exam attempts;
  both services on 8765 and 4175 respond.
