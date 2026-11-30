import { useEffect, useRef, useState } from 'react'
import { ArrowRight, Clock, Lightbulb, Timer } from 'lucide-react'

import type { AcademyApi, Drill, DrillResult, DrillSummary, Language } from '../api'
import type { Copy } from '../copy'

type Topic = 'logic' | 'algorithm' | 'sql'

interface DrillPanelProps {
  api: AcademyApi
  language: Language
  copy: Copy
  onOpenLesson: (slug: string) => void
}

const topics: Array<{ id: Topic; key: keyof Copy }> = [
  { id: 'logic', key: 'drillLogic' },
  { id: 'algorithm', key: 'drillAlgorithm' },
  { id: 'sql', key: 'drillSql' },
]

export default function DrillPanel({ api, language, copy, onOpenLesson }: DrillPanelProps) {
  const [topic, setTopic] = useState<Topic>('algorithm')
  const [drills, setDrills] = useState<Drill[]>([])
  const [index, setIndex] = useState(0)
  const [selected, setSelected] = useState('')
  const [result, setResult] = useState<DrillResult | null>(null)
  const [summary, setSummary] = useState<DrillSummary | null>(null)
  const [secondsLeft, setSecondsLeft] = useState(0)
  const [started, setStarted] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const submitting = useRef(false)
  const current = drills[index]

  useEffect(() => {
    let active = true
    setLoading(true)
    setError('')
    Promise.all([api.getDrills(topic, 8), api.getDrillSummary()])
      .then(([catalog, nextSummary]) => {
        if (!active) return
        setDrills(catalog.drills)
        setSummary(nextSummary)
        setIndex(0)
        setSelected('')
        setResult(null)
        setStarted(false)
      })
      .catch(() => { if (active) setError(copy.backendError) })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
    // The API is an injected boundary and remains stable in production.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [api, topic, language])

  useEffect(() => {
    if (!started || result || secondsLeft <= 0) return
    const timer = window.setInterval(() => setSecondsLeft((value) => value - 1), 1000)
    return () => window.clearInterval(timer)
  }, [started, result, secondsLeft])

  useEffect(() => {
    if (started && !result && secondsLeft === 0 && current) {
      setStarted(false)
      void submit(selected || copy.skipAnswer, current.seconds)
    }
    // submit is intentionally evaluated with the current drill and selection.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [secondsLeft, started, result, current, selected])

  async function submit(answer: string, elapsed?: number) {
    if (!current || loading || submitting.current) return
    submitting.current = true
    setLoading(true)
    setStarted(false)
    try {
      const next = await api.submitDrill(
        current.id,
        answer,
        elapsed ?? Math.max(0, current.seconds - secondsLeft),
      )
      setResult(next)
      setSummary(await api.getDrillSummary())
    } catch {
      setError(copy.backendError)
    } finally {
      submitting.current = false
      setLoading(false)
    }
  }

  function start() {
    if (!current) return
    setSelected('')
    setResult(null)
    setSecondsLeft(current.seconds)
    setStarted(true)
  }

  function next() {
    setResult(null)
    setSelected('')
    setStarted(false)
    setIndex((value) => (value + 1) % Math.max(1, drills.length))
  }

  return (
    <section className="drill-panel" aria-label={copy.timedDrills}>
      <div className="review-heading">
        <h2><Timer size={20} /> {copy.timedDrills}</h2>
        <span>{summary?.attempts ?? 0}</span>
      </div>
      <p className="section-note">{copy.masteryHint}</p>
      <div className="tutor-modes" aria-label={copy.masteryLab}>
        {topics.map((item) => (
          <button
            key={item.id}
            type="button"
            className={`mode-chip ${topic === item.id ? 'active' : ''}`}
            onClick={() => setTopic(item.id)}
          >
            {copy[item.key]}
          </button>
        ))}
      </div>

      {loading && drills.length === 0 && <p className="empty-state">{copy.drillLoading}</p>}
      {error && <p className="empty-state" role="alert">{error}</p>}

      {current && (
        <article className="drill-card">
          <div className="drill-meta">
            <span>{current.topic} · {current.difficulty}</span>
            <span><Clock size={14} /> {started || result ? secondsLeft : current.seconds} {copy.secondsShort}</span>
          </div>
          <p className="drill-question">{current.prompt[language]}</p>
          <div className="quiz-options">
            {current.options.map((option) => (
              <button
                key={option.en}
                type="button"
                className={`quiz-option ${selected === option[language] ? 'selected' : ''}`}
                disabled={!!result || loading || !started}
                onClick={() => setSelected(option[language])}
              >
                {option[language]}
              </button>
            ))}
          </div>
          {!started && !result && (
            <button type="button" className="primary-button" onClick={start} disabled={loading}>
              <Timer size={16} /> {copy.startDrill}
            </button>
          )}
          {started && !result && (
            <button
              type="button"
              className="primary-button"
              disabled={!selected || loading}
              onClick={() => void submit(selected)}
            >
              {copy.submitAnswer}
            </button>
          )}
          {started && secondsLeft === 0 && <p className="section-note" role="status">{copy.timeUp}</p>}

          {result && (
            <div className={`quiz-feedback ${result.correct ? 'correct' : 'incorrect'}`} role="status">
              <strong>{result.correct ? copy.drillCorrect : copy.drillIncorrect}</strong>
              {result.hints.length > 0 && (
                <div className="drill-hints">
                  <h4><Lightbulb size={15} /> {copy.drillHints}</h4>
                  {result.hints.map((hint) => <p key={hint.en}>{hint[language]}</p>)}
                </div>
              )}
              {result.explanation && (
                <div>
                  <h4>{copy.drillExplanation}</h4>
                  <p>{result.explanation[language]}</p>
                </div>
              )}
              {result.correct_option && (
                <p><strong>{copy.correctAnswer}:</strong> {result.correct_option[language]}</p>
              )}
              <button type="button" className="quiet-button" onClick={next}>
                {copy.nextDrill} <ArrowRight size={15} />
              </button>
            </div>
          )}
        </article>
      )}

      {summary && summary.weak_topics.length > 0 && (
        <div className="weak-topics">
          <h3>{copy.weakTopics}</h3>
          {summary.weak_topics.map((item) => (
            <div key={item.topic} className="weak-topic">
              <strong>{item.label[language]}</strong>
              <span>{Math.round(item.accuracy * 100)}%</span>
              {item.lesson_slugs.slice(0, 2).map((slug) => (
                <button key={slug} type="button" className="quiet-button" onClick={() => onOpenLesson(slug)}>
                  {copy.openLesson}
                </button>
              ))}
            </div>
          ))}
        </div>
      )}
    </section>
  )
}
