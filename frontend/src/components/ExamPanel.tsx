import { useEffect, useRef, useState } from 'react'
import { Check, Clock, FileCheck2, RotateCcw, X } from 'lucide-react'

import type { AcademyApi, ExamHistory, ExamResult, ExamStart, ExamSummary, Language } from '../api'
import type { Copy } from '../copy'

interface ExamPanelProps {
  api: AcademyApi
  language: Language
  copy: Copy
  onOpenLesson: (slug: string) => void
}

export default function ExamPanel({ api, language, copy, onOpenLesson }: ExamPanelProps) {
  const [exams, setExams] = useState<ExamSummary[]>([])
  const [history, setHistory] = useState<ExamHistory['attempts']>([])
  const [started, setStarted] = useState<ExamStart | null>(null)
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [result, setResult] = useState<ExamResult | null>(null)
  const [secondsLeft, setSecondsLeft] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const submitting = useRef(false)

  useEffect(() => {
    let active = true
    setLoading(true)
    Promise.all([api.getExams(), api.getExamAttempts()])
      .then(([catalog, attempts]) => {
        if (!active) return
        setExams(catalog.exams)
        setHistory(attempts.attempts)
      })
      .catch(() => { if (active) setError(copy.backendError) })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [api, copy.backendError])

  useEffect(() => {
    if (!started || result || secondsLeft <= 0) return
    const timer = window.setInterval(() => setSecondsLeft((value) => value - 1), 1000)
    return () => window.clearInterval(timer)
  }, [started, result, secondsLeft])

  useEffect(() => {
    if (started && !result && secondsLeft === 0) {
      void submit()
    }
    // submit reads the current answers and exam state.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [secondsLeft, started, result])

  async function refreshHistory() {
    setHistory((await api.getExamAttempts()).attempts)
  }

  async function start(examId: string) {
    setLoading(true)
    setError('')
    try {
      const attempt = await api.startExam(examId)
      setStarted(attempt)
      setAnswers({})
      setResult(null)
      setSecondsLeft(attempt.duration_minutes * 60)
    } catch {
      setError(copy.backendError)
    } finally {
      setLoading(false)
    }
  }

  async function submit() {
    if (!started || result || submitting.current) return
    submitting.current = true
    setLoading(true)
    try {
      const payload = started.questions.map((question) => ({
        drill_id: question.id,
        answer: answers[question.id] ?? '',
      }))
      const next = await api.submitExam(started.attempt_id, payload)
      setResult(next)
      setStarted(null)
      await refreshHistory()
    } catch {
      setError(copy.backendError)
    } finally {
      submitting.current = false
      setLoading(false)
    }
  }

  if (started) {
    return (
      <section className="exam-panel" aria-label={copy.mockExams}>
        <div className="exam-heading">
          <div>
            <p className="section-kicker"><FileCheck2 size={16} /> {copy.examInProgress}</p>
            <h2>{started.title[language]}</h2>
          </div>
          <strong className="exam-timer" aria-live="polite">
            <Clock size={16} /> {Math.floor(secondsLeft / 60)}:{String(secondsLeft % 60).padStart(2, '0')}
          </strong>
        </div>
        <p className="safe-notice">{copy.examSafety}</p>
        <ol className="exam-questions">
          {started.questions.map((question, index) => (
            <li key={question.id}>
              <p className="drill-question">{index + 1}. {question.prompt[language]}</p>
              <div className="quiz-options">
                {question.options.map((option) => (
                  <button
                    key={option.en}
                    type="button"
                    className={`quiz-option ${answers[question.id] === option[language] ? 'selected' : ''}`}
                    onClick={() => setAnswers((current) => ({ ...current, [question.id]: option[language] }))}
                  >
                    {option[language]}
                  </button>
                ))}
              </div>
            </li>
          ))}
        </ol>
        <button type="button" className="primary-button" disabled={loading} onClick={() => void submit()}>
          {copy.submitExam}
        </button>
      </section>
    )
  }

  return (
    <section className="exam-panel" aria-label={copy.mockExams}>
      <div className="review-heading">
        <h2><FileCheck2 size={20} /> {copy.mockExams}</h2>
        <span>{history.length}</span>
      </div>
      <p className="section-note">{copy.examHint}</p>
      {error && <p className="empty-state" role="alert">{error}</p>}
      {loading && exams.length === 0 && <p className="empty-state">{copy.examLoading}</p>}

      <div className="exam-list">
        {exams.map((exam) => (
          <article key={exam.id} className="exam-card">
            <div>
              <h3>{exam.title[language]}</h3>
              <p>{exam.description[language]}</p>
              <small>
                {exam.question_count} · {exam.duration_minutes} {copy.minutesShort} ·{' '}
                {Math.round(exam.pass_score * 100)}%
              </small>
            </div>
            <button
              type="button"
              className="quiet-button"
              disabled={loading}
              onClick={() => void start(exam.id)}
            >
              {copy.startExam}
            </button>
          </article>
        ))}
      </div>

      {result && (
        <div className="exam-result" aria-label={copy.examResult}>
          <div className="exam-score">
            <strong>{result.percentage}%</strong>
            <span className={result.passed ? 'pass' : 'fail'}>
              {result.passed ? copy.passed : copy.notPassed}
            </span>
          </div>
          <h3>{copy.answerReview}</h3>
          <div className="rubric">
            {result.rubric.sections.map((section) => (
              <div key={section.topic}>
                <span>{section.label[language]}</span>
                <strong>{section.correct}/{section.total}</strong>
              </div>
            ))}
          </div>
          <ol className="exam-review">
            {result.review.map((item) => (
              <li key={item.drill_id} className={item.correct ? 'correct' : 'incorrect'}>
                {item.correct ? <Check size={16} /> : <X size={16} />}
                <div>
                  <p>{item.question[language]}</p>
                  <small>{copy.yourAnswer}: {item.selected || copy.skipAnswer}</small>
                  {!item.correct && <small>{copy.correctAnswer}: {item.correct_option[language]}</small>}
                  <p>{item.explanation[language]}</p>
                </div>
              </li>
            ))}
          </ol>
          {result.weak_topics.length > 0 && (
            <div className="weak-topics">
              <h3>{copy.weakTopics}</h3>
              {result.weak_topics.map((item) => (
                <div key={item.topic} className="weak-topic">
                  <strong>{item.label[language]}</strong>
                  <span>{item.wrong} ×</span>
                  {item.lesson_slugs.slice(0, 2).map((slug) => (
                    <button key={slug} type="button" className="quiet-button" onClick={() => onOpenLesson(slug)}>
                      {copy.openLesson}
                    </button>
                  ))}
                </div>
              ))}
            </div>
          )}
          <button
            type="button"
            className="primary-button"
            onClick={() => {
              setResult(null)
              void start(result.exam_id)
            }}
          >
            <RotateCcw size={16} /> {copy.retakeExam}
          </button>
        </div>
      )}

      <div className="exam-history">
        <h3>{copy.recentAttempts}</h3>
        {history.length === 0 ? <p className="empty-state">{copy.noAttempts}</p> : (
          <ul>
            {history.map((attempt) => (
              <li key={attempt.attempt_id}>
                <span>{attempt.title[language]}</span>
                <strong>{attempt.percentage}%</strong>
              </li>
            ))}
          </ul>
        )}
      </div>
    </section>
  )
}
