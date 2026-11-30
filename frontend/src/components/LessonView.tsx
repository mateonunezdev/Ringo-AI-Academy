import { useEffect, useRef, useState } from 'react'
import {
  ArrowUp,
  Check,
  ChevronRight,
  Circle,
  Code2,
  Lightbulb,
  ListChecks,
  Pause,
  Play,
  ShieldCheck,
  Sparkles,
  Volume2,
} from 'lucide-react'

import type { Activity, Language, QuizResult, Track } from '../api'
import type { Copy } from '../copy'
import type { useVoice } from '../voice'

type Voice = ReturnType<typeof useVoice>

interface LessonViewProps {
  track: Track
  activity: Activity
  language: Language
  copy: Copy
  voice: Voice
  progressPercent: number
  onSelectActivity: (activity: Activity) => void
  onComplete: (activity: Activity) => Promise<void>
  onSubmitAnswer: (activityId: number, answer: string) => Promise<QuizResult>
  onQuizCompleted: () => Promise<void>
}

export default function LessonView({
  track,
  activity,
  language,
  copy,
  voice,
  progressPercent,
  onSelectActivity,
  onComplete,
  onSubmitAnswer,
  onQuizCompleted,
}: LessonViewProps) {
  const content = activity.content
  const [hints, setHints] = useState<Set<number>>(new Set())
  const [outlines, setOutlines] = useState<Set<number>>(new Set())
  const [quizResult, setQuizResult] = useState<QuizResult | null>(null)
  const [quizBusy, setQuizBusy] = useState(false)
  const [notebookIndex, setNotebookIndex] = useState(0)
  const [notebookStarted, setNotebookStarted] = useState(false)
  const [notebookPlaying, setNotebookPlaying] = useState(false)
  const notebookSession = useRef(0)
  const stopReadingRef = useRef(voice.stopReading)
  stopReadingRef.current = voice.stopReading

  useEffect(() => {
    notebookSession.current += 1
    setNotebookIndex(0)
    setNotebookStarted(false)
    setNotebookPlaying(false)
    setQuizResult(null)
    setHints(new Set())
    setOutlines(new Set())
    return () => {
      notebookSession.current += 1
      stopReadingRef.current()
    }
  }, [activity.id])

  function toggle(set: Set<number>, update: (next: Set<number>) => void, index: number) {
    const next = new Set(set)
    if (next.has(index)) next.delete(index)
    else next.add(index)
    update(next)
  }

  async function answer(option: string) {
    if (quizBusy) return
    setQuizBusy(true)
    try {
      const result = await onSubmitAnswer(activity.id, option)
      setQuizResult(result)
      if (result.correct) await onQuizCompleted()
    } finally {
      setQuizBusy(false)
    }
  }

  async function playNotebook(startIndex: number) {
    const chunks = content.notebook
    if (chunks.length === 0) return
    if (notebookPlaying || voice.reading) voice.stopReading()
    const session = notebookSession.current + 1
    notebookSession.current = session
    setNotebookStarted(true)
    setNotebookPlaying(true)
    async function run(index: number) {
      if (session !== notebookSession.current) return
      if (index >= chunks.length) {
        setNotebookIndex(chunks.length)
        setNotebookPlaying(false)
        return
      }
      setNotebookIndex(index)
      const completed = await voice.readText(chunks[index].text[language], language)
      if (session !== notebookSession.current) return
      if (!completed) {
        setNotebookPlaying(false)
        return
      }
      setNotebookIndex(index + 1)
      await run(index + 1)
    }
    await run(startIndex)
  }

  function pauseNotebook() {
    notebookSession.current += 1
    setNotebookPlaying(false)
    voice.stopReading()
  }

  function continueNotebook() {
    const start = notebookIndex >= content.notebook.length ? 0 : notebookIndex
    void playNotebook(start)
  }

  return (
    <section className="lesson-column" aria-labelledby="activity-title">
      <article className="lesson-card">
        <div className="activity-meta">
          <span>
            {copy.activity}
            {activity.day ? ` · ${language === 'es' ? 'Día' : 'Day'} ${activity.day}` : ''}
          </span>
          <span>{activity.estimated_minutes} {copy.minutes}</span>
        </div>
        <h2 id="activity-title">{activity.title[language]}</h2>
        <p className="lesson-summary">{activity.summary[language]}</p>

        <div className="activity-switcher" aria-label={copy.activity}>
          {track.activities.map((item) => (
            <button
              key={item.id}
              className={item.id === activity.id ? 'selected' : ''}
              onClick={() => onSelectActivity(item)}
              aria-current={item.id === activity.id ? 'step' : undefined}
            >
              {item.completed ? <Check size={15} /> : <Circle size={15} />}
              {item.title[language]}
            </button>
          ))}
        </div>

        {content.objectives[language].length > 0 && (
          <section className="content-section objectives">
            <h3><ListChecks size={18} /> {copy.objectives}</h3>
            <ul>
              {content.objectives[language].map((objective) => <li key={objective}>{objective}</li>)}
            </ul>
          </section>
        )}

        <section className="content-section">
          <h3><Sparkles size={18} /> {copy.explanation}</h3>
          {content.explanation[language].split('\n\n').map((paragraph) => (
            <p key={paragraph}>{paragraph}</p>
          ))}
        </section>

        {content.concepts.length > 0 && (
          <section className="content-section">
            <h3><ChevronRight size={18} /> {copy.concepts}</h3>
            <div className="concept-grid">
              {content.concepts.map((item) => (
                <article key={item.term.en} className="concept-card">
                  <h4>{item.term[language]}</h4>
                  <p>{item.body[language]}</p>
                </article>
              ))}
            </div>
          </section>
        )}

        {content.examples.length > 0 && (
          <section className="content-section">
            <h3><Code2 size={18} /> {copy.examples}</h3>
            <div className="example-list">
              {content.examples.map((item) => (
                <article key={item.title.en} className="example-card">
                  <div className="example-heading">
                    <h4>{item.title[language]}</h4>
                    <span>{item.language}</span>
                  </div>
                  <pre><code>{item.code}</code></pre>
                  <p>{item.explanation[language]}</p>
                </article>
              ))}
            </div>
          </section>
        )}

        {content.notebook.length > 0 && (
          <section className="content-section notebook" aria-labelledby="notebook-title">
            <div className="section-heading-row">
              <h3 id="notebook-title"><Volume2 size={18} /> {copy.notebook}</h3>
              <div className="notebook-controls">
                {notebookPlaying ? (
                  <button type="button" className="quiet-button" onClick={pauseNotebook}>
                    <Pause size={15} /> {copy.pauseNotebook}
                  </button>
                ) : notebookStarted ? (
                  <button type="button" className="quiet-button" onClick={continueNotebook}>
                    <Play size={15} /> {copy.continueNotebook}
                  </button>
                ) : (
                  <button type="button" className="quiet-button" onClick={() => void playNotebook(0)}>
                    <Play size={15} /> {copy.listenNotebook}
                  </button>
                )}
              </div>
            </div>
            <p className="section-note">{copy.notebookHint}</p>
            <ol className="notebook-list">
              {content.notebook.map((chunk, index) => (
                <li
                  key={chunk.title.en}
                  className={notebookPlaying && index === notebookIndex ? 'current' : ''}
                  aria-current={notebookPlaying && index === notebookIndex ? 'step' : undefined}
                >
                  <div className="notebook-text">
                    <h4>{chunk.title[language]}</h4>
                    <p>{chunk.text[language]}</p>
                  </div>
                  <button
                    type="button"
                    className="icon-button"
                    aria-label={`${copy.startFromHere}: ${chunk.title[language]}`}
                    onClick={() => void playNotebook(index)}
                  >
                    <Play size={15} />
                  </button>
                </li>
              ))}
            </ol>
            {voice.status && <p className="section-note" role="status">{voice.status}</p>}
          </section>
        )}

        {content.exercises.length > 0 && (
          <section className="content-section">
            <h3><Lightbulb size={18} /> {copy.practice}</h3>
            <p className="safe-notice"><ShieldCheck size={17} /> {copy.safeNotice}</p>
            <div className="exercise-list">
              {content.exercises.map((item, index) => (
                <article key={item.prompt.en} className="exercise-card">
                  <p>{item.prompt[language]}</p>
                  <div className="exercise-actions">
                    <button
                      type="button"
                      className="quiet-button"
                      aria-expanded={hints.has(index)}
                      onClick={() => toggle(hints, setHints, index)}
                    >
                      {hints.has(index) ? copy.hideHint : copy.showHint}
                    </button>
                    <button
                      type="button"
                      className="quiet-button"
                      aria-expanded={outlines.has(index)}
                      onClick={() => toggle(outlines, setOutlines, index)}
                    >
                      {outlines.has(index) ? copy.hideOutline : copy.showOutline}
                    </button>
                  </div>
                  {hints.has(index) && <p className="hint"><strong>{copy.showHint}:</strong> {item.hint[language]}</p>}
                  {outlines.has(index) && <p className="outline"><strong>{copy.showOutline}:</strong> {item.outline[language]}</p>}
                </article>
              ))}
            </div>
          </section>
        )}

        {content.quiz.options.length > 0 && (
          <section className="content-section quiz" aria-labelledby="quiz-title">
            <h3 id="quiz-title"><ListChecks size={18} /> {copy.quiz}</h3>
            <p className="quiz-question">{content.quiz.question[language]}</p>
            <div className="quiz-options">
              {content.quiz.options.map((option) => (
                <button
                  key={option.en}
                  type="button"
                  className="quiz-option"
                  disabled={quizBusy}
                  onClick={() => void answer(option[language])}
                >
                  {option[language]}
                </button>
              ))}
            </div>
            {quizResult && (
              <div
                className={`quiz-feedback ${quizResult.correct ? 'correct' : 'incorrect'}`}
                role="status"
              >
                <strong>{quizResult.correct ? copy.correctFeedback : copy.incorrectFeedback}</strong>
                <p>{quizResult.feedback[language]}</p>
                {quizResult.explanation[language] !== content.explanation[language] && (
                  <p>{quizResult.explanation[language]}</p>
                )}
              </div>
            )}
          </section>
        )}

        {(content.mistakes[language].length > 0 || content.tips[language].length > 0) && (
          <div className="two-column-notes">
            {content.mistakes[language].length > 0 && (
              <section className="content-section">
                <h3>{copy.mistakes}</h3>
                <ul>{content.mistakes[language].map((item) => <li key={item}>{item}</li>)}</ul>
              </section>
            )}
            {content.tips[language].length > 0 && (
              <section className="content-section">
                <h3>{copy.tips}</h3>
                <ul>{content.tips[language].map((item) => <li key={item}>{item}</li>)}</ul>
              </section>
            )}
          </div>
        )}

        {content.review.length > 0 && (
          <section className="content-section">
            <h3>{copy.reviewCards}</h3>
            <div className="review-card-grid">
              {content.review.map((card) => (
                <details key={card.prompt.en} className="review-card">
                  <summary>{card.prompt[language]}</summary>
                  <p>{card.answer[language]}</p>
                </details>
              ))}
            </div>
          </section>
        )}

        <div className="lesson-footer">
          <button
            className="primary-button"
            disabled={activity.completed}
            onClick={() => void onComplete(activity)}
          >
            {activity.completed ? <Check size={17} /> : <ArrowUp size={17} />}
            {activity.completed ? copy.completed : copy.complete}
          </button>
        </div>
      </article>

      <section className="pulse-card" aria-labelledby="pulse-title">
        <div>
          <p className="section-kicker">{copy.dashboard}</p>
          <h2 id="pulse-title">{copy.progress}</h2>
          <p>{track.completed_count} / {track.lesson_count} {copy.total}</p>
        </div>
        <div
          className="progress-orbit"
          style={{ '--progress': `${progressPercent * 3.6}deg` } as React.CSSProperties}
          aria-label={`${progressPercent}%`}
        >
          <strong>{progressPercent}%</strong>
        </div>
      </section>
    </section>
  )
}
