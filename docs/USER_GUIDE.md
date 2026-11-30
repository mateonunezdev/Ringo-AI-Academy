# User guide

1. Open the Academy. The route starts with the **10-day bootcamp**. Day 1 is
   complete: variables/types/operators, logical thinking and flowcharts, first
   C/Python programs, and a practice lab.
2. Choose a lesson. Use the activity switcher to move within the current day or
   long-term path. Long-term paths reuse the same lessons, so progress is shared.
3. Read the objectives, explanation, core ideas, examples, mistakes, and tips.
4. Use the **Notebook** controls. **Listen to notebook** reads one chunk at a
   time. **Pause** interrupts playback immediately. **Continue** resumes at the
   next chunk. If local Piper is unavailable, the text stays available and the
   interface says so.
5. Practice without a host runner. Each exercise has a hint and an outline. The
   Academy never executes your code; write it in your own editor and compare.
6. Answer the quiz. The server returns localized feedback. A wrong answer keeps
   the lesson incomplete and makes an adaptive review item due immediately. A
   correct answer completes the lesson.
7. Ask Ringo AI Tutor for a hint, an example, an explanation, or a quiz. The
   label **"Guided practice · scripted, not an LLM"** is intentional: the
   default tutor is a deterministic lesson guide, not a remote language model.
8. Use the **Adaptive review** panel. "I remembered it" extends the interval;
   "Review again" brings the item back. Reviews are a study aid, not a grade.
9. Use the **Mastery lab** for timed drills. Choose Logic, Algorithms, or SQL,
   start the timer, select an answer, and submit. Hints appear only after an
   attempt: the first wrong attempt reveals hint one, the second reveals hint
   two, and the third reveals the explanation and correct option. Weak topics
   link to remediation lessons.
10. Use **Mock exams** for an independent timed check. Start an exam, answer the
    predefined questions, and submit before the countdown ends. The result shows
    the score, pass mark, section rubric, per-question review, weak topics, and
    remediation lessons. Retakes create new persistent attempts.
11. Add one concrete task to the study plan. Use the language and theme controls
    in the header; both persist across reloads.
12. Use **Listen to reply** for the local Piper voice. **Stop reading** cancels
    playback. Choose English or Spanish before dictating. **Use voice input**
    checks the local Vosk model and requests browser microphone permission.
    Press **Finish and transcribe** to end early, or **Cancel voice input** to
    discard the clip. Capture ends after 15 seconds at most. A transcript enters
    the editable draft. It reaches the tutor only if you send it. Typing remains
    available at all times.

Progress, tasks, preferences, and tutor history are stored locally in the
Academy's SQLite database. The old progress rows survive the Education 2.0
migration. Do not enter sensitive personal information into tutor prompts.

The optional Ringo HTTP adapter is off by default and is only for an owner who
explicitly configures a separate endpoint. See `docs/EDUCATION_V2.md`.
