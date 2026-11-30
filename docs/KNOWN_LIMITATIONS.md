# Known limitations

- Local single-user mode only; no accounts, multi-tenancy, or public
  deployment. CORS is not authentication.
- The default tutor is deterministic and lesson-aware. It is not an LLM and the
  interface says so. The optional Ringo HTTP adapter is disabled by default and
  has not been tested against a live private Ringo endpoint in this repository.
- The curriculum now covers all requested bootcamp topics with substantive
  bilingual lessons. Day 1 is the deepest; later lessons are complete but
  shorter. The language labs still include the original starter checkpoints
  alongside the new shared lessons.
- The Academy does not execute learner code. Exercises provide hints and
  outlines only. Adding a runner would require a separate resource-isolated
  sandbox and a new security review.
- Quiz scoring accepts the displayed English or Spanish option text. It is
  intended for self-study, not high-stakes assessment.
- Timed drills and mock exams are predefined multiple-choice sets. They do not
  grade free-form SQL or code, and they do not execute learner queries. The
  timer is enforced in the UI and the server records a late submission as
  `timed_out`, but this is a family study tool, not a proctored exam.
- The drill/exam question bank is fixed and bilingual; it is not yet adaptive
  beyond the weak-topic summary and lesson recommendations.
- The optional Ringo HTTP adapter remains disabled and no live private Ringo
  endpoint was configured or contacted. The mock-contract tests cover the
  request/response shape, a local HTTP double, malformed responses, and
  fallback. This is an explicit blocker, not a claimed integration.
- Adaptive review uses a small SM-2-style interval. It is not clinically
  validated and does not model every forgetting curve.
- Local Piper and Vosk models are optional. If they are missing, the text
  remains available and the interface reports the local reader or dictation as
  unavailable. Accuracy varies with accent, room acoustics, microphone, and
  vocabulary. Browser speech synthesis is not used as a hidden fallback.
- The existing tutor history has no deletion or retention control yet. The
  conversation remains in the local SQLite database.
- The CS50 submission snapshot under `project/` is preserved and is not part of
  Education 2.0. No publishing, video upload, GitHub publication, or submission
  was performed.
- The project owner must review academic authorship and all AI disclosures.
  Education 2.0 content and code were drafted with AI assistance and are
  recorded in `AI_ASSISTANCE.md`.
