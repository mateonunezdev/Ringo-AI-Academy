# CS50 submission readiness

Official instructions verified: <https://cs50.harvard.edu/x/project/>.

## Already prepared

- Working project and detailed English README.
- AI assistance and reuse disclosures.
- Test and security evidence.
- Video script under three minutes.
- [Official submission form](https://forms.cs50.io/65ba090e-aba1-41de-a8f3-13f7701f399b)
  linked for owner review. The form requires edX sign-in and the real video URL.
- Independent repository and clean ignore rules.
- Reproducible clean-bundle script at `scripts/prepare_submission.sh`.

## Remaining steps

1. Confirm which work you personally produced, whether the essence of the
   submission is your own, whether the code comments accurately cite AI use,
   and whether you approve the academic declarations and exact files.
2. Record a demo of up to three minutes. Open with project title, name, GitHub
   and edX usernames, city and country, and recording date. Provide the public
   or unlisted video URL and approve submission of the official CS50 form.
3. Add the verified video URL to the root README, regenerate the clean
   `project/` package, and with explicit approval run
   `submit50 cs50/problems/2026/x/project` from that directory.
4. Open the official Gradebook a few minutes later and verify the recorded
   result. If eligible, claim the certificate there before the deadline.

## Personal contribution review

- Trace the original conversation model into `TutorService` and the original
  voice preferences into the settings route. Compare the cited original files
  with the adaptations and record your own specific contribution to each.
  Provider contracts, voice-style checks, and FTS5 run in standalone tests.
- Review the Codex-authored UI, routes, SQLite integration, guided tutor,
  lesson seed, tests, and voice fallback. Identify what you can substantiate
  as your own design or implementation. Use Git records to locate changes.
- A possible substantive personal contribution is designing and implementing
  the checkpoint feedback students use to learn from an incorrect answer.
  Another is designing and implementing a staged hint policy for an existing
  programming topic, with examples and tests you can explain. Choose and
  implement the work yourself if needed. A screen reader, magnification,
  keyboard navigation, or dictation for entering your own code can support
  that work. These are options for you to evaluate and are outside this patch.
