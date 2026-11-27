// Codex drafted the Academy workspace and wired saved tutor turns into initial loading.
import { FormEvent, useEffect, useRef, useState } from 'react'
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
    stopVoice: 'Cancel voice input',
    voiceConsent: 'Start on-device microphone capture for up to 15 seconds',
    voiceUnavailable: 'On-device dictation is unavailable. You can type your question.',
    voiceChecking: 'Checking on-device dictation…',
    voiceActive: 'Listening on this device…',
    voiceNoResult: 'Dictation ended without a transcript. You can type your question.',
    voiceReady: 'Transcript added to your draft.',
    voiceError: 'Dictation unavailable',
    reading: 'Reading the tutor reply…',
    localReading: 'Reading through the local speech service…',
    readEnded: 'The speech engine finished.',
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
    stopVoice: 'Cancelar entrada de voz',
    voiceConsent: 'Iniciar captura local del micrófono durante un máximo de 15 segundos',
    voiceUnavailable: 'El dictado en el dispositivo no está disponible. Puedes escribir tu pregunta.',
    voiceChecking: 'Comprobando el dictado en el dispositivo…',
    voiceActive: 'Escuchando en este dispositivo…',
    voiceNoResult: 'El dictado terminó sin transcripción. Puedes escribir tu pregunta.',
    voiceReady: 'Transcripción añadida al borrador.',
    voiceError: 'Dictado no disponible',
    reading: 'Leyendo la respuesta del tutor…',
    localReading: 'Leyendo mediante el servicio de voz local…',
    readEnded: 'El motor de voz terminó.',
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

type SpeechRecognitionEventLike = Event & {
  results: { 0: { 0: { transcript: string } } }
}

type SpeechRecognitionLike = {
  lang: string
  processLocally?: boolean
  continuous: boolean
  interimResults: boolean
  onresult: ((event: SpeechRecognitionEventLike) => void) | null
  onstart: (() => void) | null
  onaudiostart: (() => void) | null
  onerror: ((event: Event & { error: string }) => void) | null
  onend: (() => void) | null
  start(): void
  abort(): void
}

type SpeechRecognitionConstructor = {
  new (): SpeechRecognitionLike
  available?(options: { langs: string[]; processLocally: boolean }): Promise<string>
}

function speechLocale(language: Language) {
  return language === 'es' ? 'es-ES' : 'en-US'
}

function speechRecognitionConstructor(): SpeechRecognitionConstructor | undefined {
  const speechWindow = window as typeof window & {
    SpeechRecognition?: SpeechRecognitionConstructor
    webkitSpeechRecognition?: SpeechRecognitionConstructor
  }
  return speechWindow.SpeechRecognition ?? speechWindow.webkitSpeechRecognition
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
  const [voiceStatus, setVoiceStatus] = useState('')
  const [dictating, setDictating] = useState(false)
  const [reading, setReading] = useState(false)
  const stopDictation = useRef<(() => void) | null>(null)
  const stopReading = useRef<(() => void) | null>(null)

  const t = copy[language]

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

  useEffect(() => {
    function stopVoice() {
      stopDictation.current?.()
      stopReading.current?.()
    }
    window.addEventListener('pagehide', stopVoice)
    return () => {
      window.removeEventListener('pagehide', stopVoice)
      stopVoice()
    }
  }, [])

  const track = curriculum?.tracks[selectedTrack]
  const activity = track?.activities[selectedActivity]
  const replyIndex = tutorTurns.reduce((latest, turn, index) =>
    turn.role === 'assistant' ? index : latest, -1)
  const lastReply = tutorTurns[replyIndex]?.content
  const replyLanguage = tutorTurns[replyIndex - 1]?.metadata?.language ?? language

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

  // Codex added on-device gating, bounded sessions, and speech diagnostics.
  async function startVoiceInput() {
    if (stopDictation.current) {
      stopDictation.current()
      setVoiceStatus(t.voiceNoResult)
      return
    }
    const Recognition = speechRecognitionConstructor()
    if (!Recognition?.available || !window.isSecureContext) {
      console.info('[Academy voice] recognition: on-device capability unavailable')
      setVoiceStatus(t.voiceUnavailable)
      return
    }
    const recognition = new Recognition()
    if (!('processLocally' in recognition)) {
      setVoiceStatus(t.voiceUnavailable)
      return
    }
    recognition.lang = speechLocale(language)
    recognition.processLocally = true
    recognition.continuous = false
    recognition.interimResults = false
    let started = false
    let transcript = ''
    function finish(message: string, abort = false) {
      if (stopDictation.current !== cancel) return
      stopDictation.current = null
      window.clearTimeout(timer)
      setDictating(false)
      setVoiceStatus(message)
      if (abort && started) recognition.abort()
    }
    const cancel = () => finish(t.voiceNoResult, true)
    const timer = window.setTimeout(cancel, 15_000)
    stopDictation.current = cancel
    setDictating(true)
    setVoiceStatus(t.voiceChecking)
    recognition.onstart = () => console.info('[Academy voice] recognition: onstart')
    recognition.onaudiostart = () => {
      console.info('[Academy voice] recognition: onaudiostart')
      if (stopDictation.current === cancel) setVoiceStatus(t.voiceActive)
    }
    recognition.onresult = (event) => {
      if (stopDictation.current !== cancel) return
      transcript = event.results[0][0].transcript.trim()
      if (transcript) setTutorInput(transcript)
      finish(transcript ? t.voiceReady : t.voiceNoResult, true)
    }
    recognition.onerror = (event) => {
      console.info('[Academy voice] recognition: onerror', event.error)
      finish(`${t.voiceError} (${event.error}). ${t.voiceNoResult}`, true)
    }
    recognition.onend = () => {
      console.info('[Academy voice] recognition: onend', { hasTranscript: Boolean(transcript) })
      finish(transcript ? t.voiceReady : t.voiceNoResult)
    }
    try {
      const permission = await navigator.permissions?.query({ name: 'microphone' as PermissionName })
        .then((result) => result.state).catch(() => undefined)
      if (stopDictation.current !== cancel) return
      if (permission === 'denied') {
        console.info('[Academy voice] recognition: microphone permission denied')
        finish(`${t.voiceError} (not-allowed). ${t.voiceNoResult}`)
        return
      }
      const availability = await Recognition.available({
        langs: [recognition.lang], processLocally: true,
      })
      console.info(`[Academy voice] recognition lang=${recognition.lang} permission=${permission ?? 'unknown'} availability=${availability}`)
      if (stopDictation.current !== cancel) return
      if (availability !== 'available') {
        finish(t.voiceUnavailable)
        return
      }
      recognition.start()
      started = true
    } catch (error) {
      console.info('[Academy voice] recognition could not start', error)
      finish(t.voiceUnavailable, true)
    }
  }

  function speakReply() {
    if (!lastReply || stopReading.current) return
    const reply = lastReply
    const synthesis = window.speechSynthesis
    const lang = speechLocale(replyLanguage)
    const voices = synthesis?.getVoices() ?? []
    const matching = voices.filter((voice) => voice.localService
      && voice.lang.toLowerCase().split(/[-_]/)[0] === replyLanguage)
    const voice = matching.find((candidate) => candidate.lang.toLowerCase() === lang.toLowerCase())
      ?? matching[0]
    console.info(`[Academy voice] synthesis lang=${lang} voices=${voices.length} localMatches=${matching.length} selected=${voice?.lang ?? 'none'}`)

    let utterance: SpeechSynthesisUtterance | undefined
    let timer: number | undefined
    function finish(message: string) {
      if (stopReading.current !== cancel) return
      stopReading.current = null
      window.clearTimeout(timer)
      setReading(false)
      setVoiceStatus(message)
    }
    function cancel() {
      finish('')
      if (utterance) synthesis.cancel()
    }
    async function playLocally() {
      window.clearTimeout(timer)
      if (utterance) {
        utterance.onerror = null
        utterance.onend = null
        synthesis.cancel()
        utterance = undefined
      }
      setVoiceStatus(t.localReading)
      try {
        await api.readTutorReplyLocally(reply)
        console.info('[Academy voice] local reader finished')
        finish(t.readEnded)
      } catch (error) {
        console.info('[Academy voice] local reader failed', error)
        finish(t.readError)
      }
    }
    stopReading.current = cancel
    setReading(true)
    if (!voice || !window.SpeechSynthesisUtterance) {
      void playLocally()
      return
    }
    utterance = new SpeechSynthesisUtterance(reply)
    let synthesisStarted = false
    utterance.voice = voice
    utterance.lang = voice.lang
    utterance.onstart = () => {
      synthesisStarted = true
      console.info('[Academy voice] synthesis: onstart')
      window.clearTimeout(timer)
      timer = window.setTimeout(() => {
        cancel()
        setVoiceStatus(t.readError)
      }, 25_000)
    }
    utterance.onend = () => {
      console.info('[Academy voice] synthesis: onend')
      if (synthesisStarted) finish(t.readEnded)
      else void playLocally()
    }
    utterance.onerror = (event) => {
      console.info('[Academy voice] synthesis: onerror', event.error)
      void playLocally()
    }
    setVoiceStatus(t.reading)
    timer = window.setTimeout(() => {
      console.info('[Academy voice] synthesis: no start event')
      void playLocally()
    }, 4_000)
    try {
      synthesis.speak(utterance)
    } catch (error) {
      console.info('[Academy voice] synthesis could not start', error)
      void playLocally()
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
                <button type="button" className="icon-button" disabled={reading}
                  title={t.voiceConsent}
                  onClick={() => void startVoiceInput()} aria-label={dictating ? t.stopVoice : t.voice}>
                    <Mic size={18} />
                </button>
                {lastReply && (
                  <button type="button" className="icon-button" disabled={reading || dictating}
                    onClick={speakReply} aria-label={t.listen}>
                    <Volume2 size={18} />
                  </button>
                )}
                <button className="send-button" disabled={!tutorInput.trim() || tutorBusy}>
                  {t.send} <ArrowUp size={16} />
                </button>
              </div>
            </form>
            {voiceStatus && <p className="tutor-hint" role="status">{voiceStatus}</p>}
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
