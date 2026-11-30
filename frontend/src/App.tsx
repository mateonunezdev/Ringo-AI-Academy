// Codex drafted the Academy workspace and connected lessons, review, and voice.
import { FormEvent, useEffect, useState } from 'react'
import { Languages, Moon, Plus, Sun } from 'lucide-react'

import { AcademyApi, academyApi, Language, QuizResult, StudyTask, TutorMode } from './api'
import type { Activity, Curriculum, Dashboard, ReviewQueue, Track, TutorTurn } from './api'
import DrillPanel from './components/DrillPanel'
import ExamPanel from './components/ExamPanel'
import LessonView from './components/LessonView'
import ReviewPanel from './components/ReviewPanel'
import RoutePanel from './components/RoutePanel'
import TutorPanel from './components/TutorPanel'
import { copy } from './copy'
import { useVoice } from './voice'
import './styles.css'

interface AppProps {
  api?: AcademyApi
}

function stored(key: string, fallback: string) {
  try {
    return window.localStorage.getItem(key) ?? fallback
  } catch {
    return fallback
  }
}

function save(key: string, value: string) {
  try {
    window.localStorage.setItem(key, value)
  } catch {
    // Private browsing or a test environment may disable storage.
  }
}

export default function App({ api = academyApi }: AppProps) {
  const [language, setLanguage] = useState<Language>(() => stored('academy.language', 'en') as Language)
  const [dark, setDark] = useState(() => stored('academy.theme', 'light') === 'dark')
  const [curriculum, setCurriculum] = useState<Curriculum | null>(null)
  const [dashboard, setDashboard] = useState<Dashboard | null>(null)
  const [tasks, setTasks] = useState<StudyTask[]>([])
  const [review, setReview] = useState<ReviewQueue>({ due: [], upcoming: [], total_due: 0 })
  const [selectedTrackSlug, setSelectedTrackSlug] = useState(() => stored('academy.track', 'bootcamp-day-1'))
  const [selectedActivityId, setSelectedActivityId] = useState<number | null>(() => {
    const saved = Number(stored('academy.activity', ''))
    return Number.isInteger(saved) && saved > 0 ? saved : null
  })
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [tutorInput, setTutorInput] = useState('')
  const [tutorTurns, setTutorTurns] = useState<TutorTurn[]>([])
  const [tutorBusy, setTutorBusy] = useState(false)
  const [taskTitle, setTaskTitle] = useState('')
  const t = copy[language]
  const voice = useVoice(api, language, t, setTutorInput)

  const track = curriculum?.tracks.find((item) => item.slug === selectedTrackSlug)
    ?? curriculum?.tracks[0]
  const activity = track?.activities.find((item) => item.id === selectedActivityId)
    ?? track?.activities[0]

  async function refresh() {
    const [nextCurriculum, nextDashboard, nextReview] = await Promise.all([
      api.getCurriculum(),
      api.getDashboard(),
      api.getReview(),
    ])
    setCurriculum(nextCurriculum)
    setDashboard(nextDashboard)
    setReview(nextReview)
    return nextCurriculum
  }

  async function load() {
    setLoading(true)
    setError('')
    try {
      const [nextCurriculum, nextDashboard, nextTasks, savedTurns, nextReview] = await Promise.all([
        api.getCurriculum(),
        api.getDashboard(),
        api.getTasks(),
        api.getTutorHistory(),
        api.getReview(),
      ])
      setCurriculum(nextCurriculum)
      setDashboard(nextDashboard)
      setTasks(nextTasks)
      setTutorTurns(savedTurns)
      setReview(nextReview)
      const existing = nextCurriculum.tracks.find((item) => item.slug === selectedTrackSlug)
        ?? nextCurriculum.tracks[0]
      if (existing) {
        setSelectedTrackSlug(existing.slug)
        const preferred = selectedActivityId !== null
          && existing.activities.some((item) => item.id === selectedActivityId)
          ? selectedActivityId
          : (existing.activities.find((item) => !item.completed) ?? existing.activities[0])?.id ?? null
        setSelectedActivityId(preferred)
      }
    } catch (loadError) {
      setError(loadError instanceof Error ? loadError.message : t.loadError)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void load()
    // The API object is an injected boundary and remains stable in production.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [api])

  useEffect(() => {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light'
    document.documentElement.lang = language
    save('academy.language', language)
    save('academy.theme', dark ? 'dark' : 'light')
  }, [dark, language])

  useEffect(() => {
    save('academy.track', selectedTrackSlug)
    if (selectedActivityId !== null) save('academy.activity', String(selectedActivityId))
  }, [selectedTrackSlug, selectedActivityId])

  function selectTrack(next: Track) {
    setSelectedTrackSlug(next.slug)
    setSelectedActivityId(
      (next.activities.find((item) => !item.completed) ?? next.activities[0])?.id ?? null,
    )
  }

  function selectActivity(next: Activity) {
    setSelectedTrackSlug(track?.slug ?? selectedTrackSlug)
    setSelectedActivityId(next.id)
  }

  async function completeActivity(current: Activity) {
    await api.completeActivity(current.id)
    await refresh()
  }

  async function submitAnswer(activityId: number, answer: string): Promise<QuizResult> {
    return api.submitAnswer(activityId, answer)
  }

  async function askTutor(message: string, mode: TutorMode) {
    if (!message.trim() || tutorBusy) return
    setTutorTurns((turns) => [
      ...turns,
      { role: 'user', content: message, metadata: { language, mode } },
    ])
    setTutorBusy(true)
    try {
      const response = await api.sendTutorMessage(
        message,
        language,
        'beginner',
        activity?.id ?? null,
        mode,
      )
      setTutorTurns((turns) => [
        ...turns,
        {
          role: 'assistant',
          content: response.reply,
          metadata: { provider: response.provider, language, mode },
        },
      ])
    } catch {
      setTutorTurns((turns) => [
        ...turns,
        {
          role: 'assistant',
          content: t.backendError,
          metadata: { provider: 'local-guided', language, mode },
        },
      ])
    } finally {
      setTutorBusy(false)
    }
  }

  async function sendTutorMessage(event: FormEvent) {
    event.preventDefault()
    const message = tutorInput.trim()
    if (!message) return
    setTutorInput('')
    await askTutor(message, 'auto')
  }

  function quickAsk(mode: TutorMode) {
    const prompts: Record<TutorMode, { en: string; es: string }> = {
      auto: { en: 'Help me with this lesson.', es: 'Ayúdame con esta lección.' },
      explain: { en: 'Explain this lesson simply.', es: 'Explica esta lección de forma sencilla.' },
      example: { en: 'Give me a worked example.', es: 'Dame un ejemplo resuelto.' },
      hint: { en: 'Give me a hint for the exercise.', es: 'Dame una pista para el ejercicio.' },
      quiz: { en: 'Quiz me on this lesson.', es: 'Hazme preguntas sobre esta lección.' },
    }
    void askTutor(prompts[mode][language], mode)
  }

  async function handleReview(activityId: number, remembered: boolean) {
    await api.reviewActivity(activityId, remembered)
    setReview(await api.getReview())
    setDashboard(await api.getDashboard())
  }

  function openReview(activityId: number) {
    const owner = curriculum?.tracks.find((item) =>
      item.activities.some((candidate) => candidate.id === activityId))
    if (!owner) return
    setSelectedTrackSlug(owner.slug)
    setSelectedActivityId(activityId)
    document.getElementById('activity-title')?.scrollIntoView({ behavior: 'smooth' })
  }

  function openLessonSlug(slug: string) {
    const owner = curriculum?.tracks.find((item) =>
      item.activities.some((candidate) => candidate.slug === slug))
    const target = owner?.activities.find((candidate) => candidate.slug === slug)
    if (!owner || !target) return
    setSelectedTrackSlug(owner.slug)
    setSelectedActivityId(target.id)
    document.getElementById('activity-title')?.scrollIntoView({ behavior: 'smooth' })
  }

  async function addTask(event: FormEvent) {
    event.preventDefault()
    const title = taskTitle.trim()
    if (!title) return
    const created = await api.createTask(title, null)
    setTasks((current) => [created, ...current])
    setTaskTitle('')
  }

  if (loading) {
    return (
      <main className="status-screen" aria-live="polite">
        <span className="brand-mark" aria-hidden="true">R</span>
        <p>{t.loading}</p>
      </main>
    )
  }

  if (error || !curriculum || !dashboard || !track || !activity) {
    return (
      <main className="status-screen" role="alert">
        <h1>Ringo AI Academy</h1>
        <p>{error || t.loadError}</p>
        <button className="primary-button" onClick={() => void load()}>{t.tryAgain}</button>
      </main>
    )
  }

  return (
    <div className="academy-shell">
      <header className="topbar">
        <a className="brand" href="#main-content" aria-label="Ringo AI Academy home">
          <span className="brand-mark" aria-hidden="true">R</span>
          <span>
            <strong>Ringo AI</strong>
            <small>Academy · Education 2.0</small>
          </span>
        </a>
        <div className="topbar-actions">
          <button
            className="quiet-button"
            onClick={() => setLanguage(language === 'en' ? 'es' : 'en')}
            aria-label={t.language}
          >
            <Languages size={17} aria-hidden="true" /> {t.language}
          </button>
          <button className="icon-button" onClick={() => setDark(!dark)} aria-label={t.theme}>
            {dark ? <Sun size={19} /> : <Moon size={19} />}
          </button>
        </div>
      </header>

      <main id="main-content" className="learning-layout">
        <RoutePanel
          curriculum={curriculum}
          language={language}
          copy={t}
          selectedTrackSlug={track.slug}
          onSelectTrack={selectTrack}
        />

        <LessonView
          track={track}
          activity={activity}
          language={language}
          copy={t}
          voice={voice}
          progressPercent={dashboard.progress_percent}
          onSelectActivity={selectActivity}
          onComplete={completeActivity}
          onSubmitAnswer={submitAnswer}
          onQuizCompleted={async () => { await refresh() }}
        />

        <aside className="companion-column">
          <TutorPanel
            activity={activity}
            language={language}
            copy={t}
            voice={voice}
            turns={tutorTurns}
            input={tutorInput}
            busy={tutorBusy}
            onInput={setTutorInput}
            onSend={sendTutorMessage}
            onQuickAsk={quickAsk}
          />

          <ReviewPanel
            review={review}
            language={language}
            copy={t}
            onReview={handleReview}
            onOpen={openReview}
          />

          <DrillPanel
            api={api}
            language={language}
            copy={t}
            onOpenLesson={openLessonSlug}
          />

          <ExamPanel
            api={api}
            language={language}
            copy={t}
            onOpenLesson={openLessonSlug}
          />

          <section className="tasks-card" aria-labelledby="tasks-title">
            <div className="tasks-heading">
              <h2 id="tasks-title">{t.tasks}</h2>
              <span>{tasks.length}</span>
            </div>
            <form onSubmit={addTask} className="task-form">
              <label htmlFor="task-title">{t.newTask}</label>
              <div>
                <input
                  id="task-title"
                  value={taskTitle}
                  onChange={(event) => setTaskTitle(event.target.value)}
                  placeholder={t.taskPlaceholder}
                  maxLength={160}
                />
                <button className="icon-button" aria-label={t.addTask} disabled={!taskTitle.trim()}>
                  <Plus size={18} />
                </button>
              </div>
            </form>
            <ul className="task-list">
              {tasks.map((task) => <li key={task.id}>{task.title}</li>)}
            </ul>
            {tasks.length === 0 && <p className="empty-state">{t.noTasks}</p>}
          </section>
        </aside>
      </main>
    </div>
  )
}
