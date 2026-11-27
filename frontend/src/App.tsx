// Codex drafted the Academy workspace and wired saved tutor turns into initial loading.
import { FormEvent, useEffect, useState } from 'react'
import {
  ArrowUp,
  BookOpen,
  Check,
  Circle,
  Languages,
  Mic,
  Moon,
  Plus,
  Sparkles,
  Sun,
  Volume2,
} from 'lucide-react'

import { AcademyApi, academyApi, Language, StudyTask } from './api'
import type { Activity, Curriculum, Dashboard, TutorTurn } from './api'
import { useVoice } from './voice'
import './styles.css'

const copy = {
  en: {
    route: 'Your learning route',
    routeHint: 'Choose a language, then move one concept at a time.',
    dashboard: 'Learning pulse',
    progress: 'Course progress',
    complete: 'Mark complete',
    completed: 'Completed',
    tutorHint: 'Ask for a hint, an analogy, or a smaller example.',
    tutorPlaceholder: 'What would you like to understand?',
    send: 'Send',
    provider: 'Local guided mode',
    listen: 'Listen to reply',
    voice: 'Use voice input',
    stopVoice: 'Finish and transcribe',
    cancelVoice: 'Cancel voice input',
    stopReading: 'Stop reading',
    voiceConsent: 'Start on-device microphone capture for up to 15 seconds',
    voiceUnavailable: 'On-device dictation is unavailable. You can type your question.',
    voiceChecking: 'Checking on-device dictation…',
    voiceActive: 'Listening on this device…',
    voiceNoResult: 'Dictation ended without a transcript. You can type your question.',
    voiceReady: 'Transcript added to your draft.',
    voiceError: 'Dictation failed. You can type your question.',
    voiceDenied: 'Microphone permission was denied. You can type your question.',
    voiceCanceled: 'Dictation canceled.',
    voiceDecoding: 'Transcribing on this computer…',
    reading: 'Reading the tutor reply…',
    readEnded: 'Playback finished.',
    readBusy: 'The tutor is already playing in another tab.',
    readError: 'Audio reading unavailable. The reply is available as text.',
    tasks: 'Study plan',
    newTask: 'New study task',
    taskPlaceholder: 'e.g. Review Python loops',
    addTask: 'Add task',
    noTasks: 'No tasks yet. Add one small next step.',
    loadError: 'The Academy API is unavailable. Start the backend and try again.',
    tryAgain: 'Try again',
    loading: 'Building your learning map…',
    theme: 'Toggle color theme',
    language: 'Español',
    activity: 'Current activity',
    total: 'activities complete',
  },
  es: {
    route: 'Tu ruta de aprendizaje',
    routeHint: 'Elige un lenguaje y avanza un concepto a la vez.',
    dashboard: 'Pulso de aprendizaje',
    progress: 'Progreso del curso',
    complete: 'Marcar como completa',
    completed: 'Completada',
    tutorHint: 'Pide una pista, una analogía o un ejemplo más pequeño.',
    tutorPlaceholder: '¿Qué quieres comprender?',
    send: 'Enviar',
    provider: 'Modo guiado local',
    listen: 'Escuchar respuesta',
    voice: 'Usar entrada de voz',
    stopVoice: 'Terminar y transcribir',
    cancelVoice: 'Cancelar entrada de voz',
    stopReading: 'Detener lectura',
    voiceConsent: 'Iniciar captura local del micrófono durante un máximo de 15 segundos',
    voiceUnavailable: 'El dictado en el dispositivo no está disponible. Puedes escribir tu pregunta.',
    voiceChecking: 'Comprobando el dictado en el dispositivo…',
    voiceActive: 'Escuchando en este dispositivo…',
    voiceNoResult: 'El dictado terminó sin transcripción. Puedes escribir tu pregunta.',
    voiceReady: 'Transcripción añadida al borrador.',
    voiceError: 'El dictado falló. Puedes escribir tu pregunta.',
    voiceDenied: 'Se denegó el permiso del micrófono. Puedes escribir tu pregunta.',
    voiceCanceled: 'Dictado cancelado.',
    voiceDecoding: 'Transcribiendo en este equipo…',
    reading: 'Leyendo la respuesta del tutor…',
    readEnded: 'Reproducción terminada.',
    readBusy: 'El tutor ya se está reproduciendo en otra pestaña.',
    readError: 'Lectura de audio no disponible. Puedes leer la respuesta en pantalla.',
    tasks: 'Plan de estudio',
    newTask: 'Nueva tarea de estudio',
    taskPlaceholder: 'Ej. Repasar bucles de Python',
    addTask: 'Añadir tarea',
    noTasks: 'Aún no hay tareas. Añade un siguiente paso pequeño.',
    loadError: 'La API de Academy no está disponible. Inicia el backend e inténtalo otra vez.',
    tryAgain: 'Reintentar',
    loading: 'Construyendo tu mapa de aprendizaje…',
    theme: 'Cambiar tema de color',
    language: 'English',
    activity: 'Actividad actual',
    total: 'actividades completadas',
  },
} as const

interface AppProps {
  api?: AcademyApi
}


export default function App({ api = academyApi }: AppProps) {
  const [language, setLanguage] = useState<Language>('en')
  const [dark, setDark] = useState(false)
  const [curriculum, setCurriculum] = useState<Curriculum | null>(null)
  const [dashboard, setDashboard] = useState<Dashboard | null>(null)
  const [tasks, setTasks] = useState<StudyTask[]>([])
  const [selectedTrack, setSelectedTrack] = useState(0)
  const [selectedActivity, setSelectedActivity] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [tutorInput, setTutorInput] = useState('')
  const [tutorTurns, setTutorTurns] = useState<TutorTurn[]>([])
  const [tutorBusy, setTutorBusy] = useState(false)
  const [taskTitle, setTaskTitle] = useState('')
  const t = copy[language]
  const voice = useVoice(api, language, t, setTutorInput)

  async function load() {
    setLoading(true)
    setError('')
    try {
      const [nextCurriculum, nextDashboard, nextTasks, savedTurns] = await Promise.all([
        api.getCurriculum(),
        api.getDashboard(),
        api.getTasks(),
        api.getTutorHistory(),
      ])
      setCurriculum(nextCurriculum)
      setDashboard(nextDashboard)
      setTasks(nextTasks)
      setTutorTurns(savedTurns)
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
  }, [dark, language])


  const track = curriculum?.tracks[selectedTrack]
  const activity = track?.activities[selectedActivity]
  const replyIndex = tutorTurns.reduce((latest, turn, index) =>
    turn.role === 'assistant' ? index : latest, -1)
  const lastReply = tutorTurns[replyIndex]?.content

  async function completeActivity(current: Activity) {
    await api.completeActivity(current.id)
    const [nextCurriculum, nextDashboard] = await Promise.all([
      api.getCurriculum(),
      api.getDashboard(),
    ])
    setCurriculum(nextCurriculum)
    setDashboard(nextDashboard)
  }

  async function sendTutorMessage(event: FormEvent) {
    event.preventDefault()
    const message = tutorInput.trim()
    if (!message || tutorBusy) return
    setTutorTurns((turns) => [...turns, { role: 'user', content: message, metadata: { language } }])
    setTutorInput('')
    setTutorBusy(true)
    try {
      const response = await api.sendTutorMessage(message, language)
      setTutorTurns((turns) => [...turns, { role: 'assistant', content: response.reply }])
    } catch {
      setTutorTurns((turns) => [
        ...turns,
        {
          role: 'assistant',
          content:
            language === 'es'
              ? 'No pude responder. Comprueba que la API esté activa.'
              : 'I could not answer. Check that the API is running.',
        },
      ])
    } finally {
      setTutorBusy(false)
    }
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
            <small>Academy</small>
          </span>
        </a>
        <div className="topbar-actions">
          <button
            className="quiet-button"
            onClick={() => setLanguage(language === 'en' ? 'es' : 'en')}
            aria-label={t.language === 'Español' ? 'Español' : 'English'}
          >
            <Languages size={17} aria-hidden="true" /> {t.language}
          </button>
          <button className="icon-button" onClick={() => setDark(!dark)} aria-label={t.theme}>
            {dark ? <Sun size={19} /> : <Moon size={19} />}
          </button>
        </div>
      </header>

      <main id="main-content" className="learning-layout">
        <nav className="route-panel" aria-labelledby="route-title">
          <div className="panel-heading">
            <p className="section-kicker"><BookOpen size={17} /> Ringo Coding Academy</p>
            <h1 id="route-title">{t.route}</h1>
            <p>{t.routeHint}</p>
          </div>
          <div className="route-list">
            {curriculum.tracks.map((item, index) => (
              <button
                key={item.slug}
                className={`route-node ${selectedTrack === index ? 'active' : ''}`}
                onClick={() => {
                  setSelectedTrack(index)
                  setSelectedActivity(0)
                }}
                aria-current={selectedTrack === index ? 'step' : undefined}
              >
                <span className="route-dot" aria-hidden="true">
                  {item.completed_count === item.lesson_count ? <Check size={14} /> : index + 1}
                </span>
                <span>
                  <strong>{item.title[language]}</strong>
                  <small>{item.description[language]}</small>
                </span>
              </button>
            ))}
          </div>
        </nav>

        <section className="lesson-column" aria-labelledby="activity-title">
          <article className="lesson-card">
            <div className="activity-meta">
              <span>{t.activity}</span>
              <span>{selectedActivity + 1} / {track.activities.length}</span>
            </div>
            <h2 id="activity-title">{activity.title[language]}</h2>
            <p className="lesson-summary">{activity.summary[language]}</p>
            <div className="activity-switcher" aria-label="Track activities">
              {track.activities.map((item, index) => (
                <button
                  key={item.id}
                  className={index === selectedActivity ? 'selected' : ''}
                  onClick={() => setSelectedActivity(index)}
                >
                  {item.completed ? <Check size={15} /> : <Circle size={15} />}
                  {item.title[language]}
                </button>
              ))}
            </div>
            <div className="learning-prompt">
              <Sparkles size={21} aria-hidden="true" />
              <p>{activity.prompt?.[language] ?? activity.summary[language]}</p>
            </div>
            <button
              className="primary-button"
              disabled={activity.completed}
              onClick={() => void completeActivity(activity)}
            >
              {activity.completed ? <Check size={17} /> : <ArrowUp size={17} />}
              {activity.completed ? t.completed : t.complete}
            </button>
          </article>

          <section className="pulse-card" aria-labelledby="pulse-title">
            <div>
              <p className="section-kicker">{t.dashboard}</p>
              <h2 id="pulse-title">{t.progress}</h2>
              <p>{dashboard.completed_activities} / {dashboard.total_activities} {t.total}</p>
            </div>
            <div
              className="progress-orbit"
              style={{ '--progress': `${dashboard.progress_percent * 3.6}deg` } as React.CSSProperties}
              aria-label={`${dashboard.progress_percent}%`}
            >
              <strong>{dashboard.progress_percent}%</strong>
            </div>
          </section>
        </section>

        <aside className="companion-column">
          <section className="tutor-card" aria-label="Ringo AI Tutor">
            <div className="tutor-heading">
              <span className="tutor-orb" aria-hidden="true"><Sparkles size={18} /></span>
              <div>
                <h2>Ringo AI Tutor</h2>
                <p>{t.provider}</p>
              </div>
            </div>
            <p className="tutor-hint">{t.tutorHint}</p>
            <div className="conversation" aria-live="polite">
              {tutorTurns.map((turn, index) => (
                <p key={`${turn.role}-${index}`} className={`message ${turn.role}`}>
                  {turn.content}
                </p>
              ))}
            </div>
            <form className="tutor-form" onSubmit={sendTutorMessage}>
              <label className="sr-only" htmlFor="tutor-input">{t.tutorPlaceholder}</label>
              <textarea
                id="tutor-input"
                value={tutorInput}
                onChange={(event) => setTutorInput(event.target.value)}
                placeholder={t.tutorPlaceholder}
                rows={3}
                maxLength={4000}
              />
              <div className="form-actions">
                <button type="button" className="icon-button"
                  disabled={voice.reading || (voice.dictating && !voice.capturing)}
                  title={t.voiceConsent}
                  onClick={voice.capturing ? voice.finish : () => void voice.start()}
                  aria-label={voice.capturing ? t.stopVoice : t.voice}>
                    <Mic size={18} />
                </button>
                {voice.dictating && (
                  <button type="button" className="quiet-button" onClick={voice.cancel}>
                    {t.cancelVoice}
                  </button>
                )}
                {lastReply && (
                  <button type="button" className="icon-button" disabled={voice.dictating}
                    onClick={voice.reading ? voice.stopReading : () => void voice.read(lastReply)}
                    aria-label={voice.reading ? t.stopReading : t.listen}>
                    <Volume2 size={18} />
                  </button>
                )}
                <button className="send-button" disabled={!tutorInput.trim() || tutorBusy}>
                  {t.send} <ArrowUp size={16} />
                </button>
              </div>
            </form>
            {voice.status && <p className="tutor-hint" role="status">{voice.status}</p>}
          </section>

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
              {tasks.map((task) => <li key={task.id}><Circle size={15} /> {task.title}</li>)}
            </ul>
            {tasks.length === 0 && <p className="empty-state">{t.noTasks}</p>}
          </section>
        </aside>
      </main>
    </div>
  )
}
