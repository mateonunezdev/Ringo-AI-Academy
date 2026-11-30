import { act, render, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, beforeEach, vi } from 'vitest'

import App from '../src/App'
import type { AcademyApi, Activity, ReviewQueue } from '../src/api'

const content = {
  objectives: {
    en: ['Name a variable', 'Predict an expression', 'Explain a type'],
    es: ['Nombrar una variable', 'Predecir una expresión', 'Explicar un tipo'],
  },
  explanation: {
    en: 'A variable is a name attached to a value. A type says which operations make sense. Trace one expression before running it.',
    es: 'Una variable es un nombre asociado a un valor. Un tipo dice qué operaciones tienen sentido. Traza una expresión antes de ejecutarla.',
  },
  concepts: [
    {
      term: { en: 'Variable', es: 'Variable' },
      body: { en: 'A name bound to a value.', es: 'Un nombre ligado a un valor.' },
    },
  ],
  examples: [
    {
      title: { en: 'Track a temperature', es: 'Registrar una temperatura' },
      language: 'python',
      code: 'celsius = 21\nprint(celsius)',
      explanation: { en: 'The variable stores the result.', es: 'La variable guarda el resultado.' },
    },
  ],
  notebook: [
    {
      title: { en: 'Say it plainly', es: 'Dilo con claridad' },
      text: {
        en: 'A variable is a name for a value. Pause here.',
        es: 'Una variable es un nombre para un valor. Pausa aquí.',
      },
    },
    {
      title: { en: 'Trace it', es: 'Traza' },
      text: { en: 'Trace the expression by hand.', es: 'Traza la expresión a mano.' },
    },
  ],
  exercises: [
    {
      prompt: { en: 'Write the expression for 17 cookies and 5 children.', es: 'Escribe la expresión para 17 galletas y 5 niños.' },
      hint: { en: 'Use // and %.', es: 'Usa // y %.' },
      outline: { en: '17 // 5 = 3 and 17 % 5 = 2.', es: '17 // 5 = 3 y 17 % 5 = 2.' },
    },
  ],
  quiz: {
    question: { en: 'What is 7 // 2?', es: '¿Cuánto es 7 // 2?' },
    options: [
      { en: '3', es: '3' },
      { en: '3.5', es: '3.5' },
    ],
    feedback: {
      correct: { en: 'Correct. Integer division keeps 3.', es: 'Correcto. La división entera conserva 3.' },
      incorrect: { en: 'Not quite. // drops the fraction.', es: 'No exactamente. // quita la fracción.' },
    },
  },
  mistakes: { en: ['Confusing / and //'], es: ['Confundir / y //'] },
  tips: { en: ['Trace by hand'], es: ['Traza a mano'] },
  review: [
    {
      prompt: { en: 'What is a variable?', es: '¿Qué es una variable?' },
      answer: { en: 'A name for a value.', es: 'Un nombre para un valor.' },
    },
  ],
}

const lesson: Activity = {
  id: 1,
  slug: 'variables-types-operators',
  title: { en: 'Variables, types, and operators', es: 'Variables, tipos y operadores' },
  summary: { en: 'Predict an expression.', es: 'Predice una expresión.' },
  kind: 'lesson',
  day: 1,
  estimated_minutes: 30,
  options: [],
  completed: false,
  content,
}

const curriculum = {
  tracks: [
    {
      slug: 'bootcamp-day-1',
      mode: 'bootcamp' as const,
      day: 1,
      title: { en: 'Day 1 · Variables and logical thinking', es: 'Día 1 · Variables y pensamiento lógico' },
      description: { en: 'Start here', es: 'Empieza aquí' },
      lesson_count: 1,
      completed_count: 0,
      activities: [lesson],
    },
    {
      slug: 'foundations',
      mode: 'track' as const,
      day: null,
      title: { en: 'Programming foundations', es: 'Fundamentos de programación' },
      description: { en: 'A durable path', es: 'Una ruta duradera' },
      lesson_count: 1,
      completed_count: 0,
      activities: [lesson],
    },
  ],
}

const drill = {
  id: 'alg-binary-search',
  topic: 'algorithm' as const,
  difficulty: 'core',
  seconds: 90,
  prompt: { en: 'What is the complexity of binary search?', es: '¿Cuál es la complejidad de la búsqueda binaria?' },
  options: [
    { en: 'O(log n)', es: 'O(log n)' },
    { en: 'O(n)', es: 'O(n)' },
  ],
  lesson_slug: 'variables-types-operators',
}

const examSummary = {
  id: 'family-readiness-1',
  title: { en: 'Family readiness mock exam', es: 'Examen simulado de preparación familiar' },
  description: { en: 'A balanced check.', es: 'Una prueba equilibrada.' },
  duration_minutes: 20,
  pass_score: 0.7,
  question_count: 1,
  sections: [{ topic: 'algorithm', label: { en: 'Algorithms', es: 'Algoritmos' } }],
}

const examStart = {
  attempt_id: 7,
  exam_id: 'family-readiness-1',
  title: examSummary.title,
  description: examSummary.description,
  started_at: '2026-11-30T12:00:00Z',
  expires_at: '2026-11-30T12:20:00Z',
  duration_minutes: 20,
  pass_score: 0.7,
  sections: examSummary.sections,
  questions: [drill],
}

const examResult = {
  attempt_id: 7,
  exam_id: 'family-readiness-1',
  title: examSummary.title,
  started_at: examStart.started_at,
  expires_at: examStart.expires_at,
  submitted_at: '2026-11-30T12:10:00Z',
  score: 0,
  max_score: 1,
  percentage: 0,
  passed: false,
  rubric: {
    pass_score: 0.7,
    passed: false,
    sections: [{ topic: 'algorithm', label: { en: 'Algorithms', es: 'Algoritmos' }, correct: 0, total: 1 }],
  },
  answers: {},
  review: [
    {
      drill_id: drill.id,
      topic: 'algorithm',
      question: drill.prompt,
      selected: 'O(n)',
      correct: false,
      correct_option: drill.options[0],
      explanation: { en: 'Binary search halves the range.', es: 'La búsqueda binaria divide el rango.' },
      lesson_slug: 'variables-types-operators',
    },
  ],
  weak_topics: [
    {
      topic: 'algorithm',
      label: { en: 'Algorithms', es: 'Algoritmos' },
      wrong: 1,
      lesson_slugs: ['variables-types-operators'],
    },
  ],
  duration_seconds: 600,
  timed_out: false,
}

const reviewQueue: ReviewQueue = {
  due: [
    {
      activity_id: 1,
      slug: 'variables-types-operators',
      title: { en: 'Variables, types, and operators', es: 'Variables, tipos y operadores' },
      due_at: '2026-11-29T12:00:00Z',
      interval_days: 1,
      lapses: 0,
    },
  ],
  upcoming: [],
  total_due: 1,
}

beforeEach(() => {
  window.localStorage.clear()
})

afterEach(() => {
  vi.unstubAllGlobals()
})

function createApi(): AcademyApi {
  let queue: ReviewQueue = structuredClone(reviewQueue)
  return {
    getCurriculum: async () => curriculum,
    getDashboard: async () => ({
      completed_activities: 0,
      total_activities: 1,
      progress_percent: 0,
      active_tasks: 0,
      tutor_messages: 0,
      review_due: queue.total_due,
    }),
    getTasks: async () => [],
    getTutorHistory: async () => [],
    getReview: async () => queue,
    getDrills: async () => ({
      drills: [drill],
      topics: [
        { id: 'logic', label: { en: 'Logic', es: 'Lógica' } },
        { id: 'algorithm', label: { en: 'Algorithms', es: 'Algoritmos' } },
        { id: 'sql', label: { en: 'SQL', es: 'SQL' } },
      ],
    }),
    submitDrill: async () => ({
      drill_id: drill.id,
      correct: false,
      attempt_count: 1,
      hints: [{ en: 'Halve the range each step.', es: 'Divide el rango en cada paso.' }],
      explanation: null,
      correct_option: null,
    }),
    getDrillSummary: async () => ({ attempts: 0, topics: [], weak_topics: [] }),
    getExams: async () => ({ exams: [examSummary] }),
    startExam: async () => examStart,
    submitExam: async () => examResult,
    getExamAttempt: async () => examResult,
    getExamAttempts: async () => ({ attempts: [] }),
    readTutorReplyLocally: async () => { throw new Error('Reader unavailable') },
    readText: async () => new Blob([new Uint8Array([1, 2])]),
    dictationAvailable: async () => false,
    transcribeAudio: async () => '',
    createTask: async (title, dueDate) => ({ id: 1, title, due_date: dueDate, completed: false }),
    completeActivity: async () => ({ completed: true }),
    submitAnswer: async () => ({
      correct: true,
      completed: true,
      feedback: { en: 'Correct. Integer division keeps 3.', es: 'Correcto. La división entera conserva 3.' },
      explanation: { en: '// keeps the whole part.', es: '// conserva la parte entera.' },
    }),
    reviewActivity: async (activityId, remembered) => {
      queue = { due: [], upcoming: [], total_due: 0 }
      return {
        activity_id: activityId,
        remembered,
        due_at: '2026-12-01T12:00:00Z',
        interval_days: 2,
      }
    },
    sendTutorMessage: async () => ({
      reply: 'Hint for “Variables”: start with a small example.',
      provider: 'local-guided',
    }),
  }
}

test('renders the rich Day 1 lesson and honest safety notice', async () => {
  render(<App api={createApi()} />)

  expect(await screen.findByRole('heading', { name: /your learning route/i })).toBeVisible()
  expect(screen.getByRole('heading', { name: /variables, types, and operators/i })).toBeVisible()
  expect(screen.getByText(/a variable is a name attached to a value/i)).toBeVisible()
  expect(screen.getByText(/the academy never runs your code/i)).toBeVisible()
  expect(screen.getByRole('heading', { name: /notebook/i })).toBeVisible()
  expect(screen.getByRole('heading', { name: /check your understanding/i })).toBeVisible()
  expect(screen.getByText(/0%/)).toBeVisible()
})

test('switches the whole lesson and interface to Spanish', async () => {
  const user = userEvent.setup()
  render(<App api={createApi()} />)
  await screen.findByRole('heading', { name: 'Variables, types, and operators' })

  await user.click(screen.getByRole('button', { name: /español/i }))

  expect(screen.getByRole('heading', { name: /tu ruta de aprendizaje/i })).toBeVisible()
  expect(screen.getByRole('heading', { name: 'Variables, tipos y operadores' })).toBeVisible()
  expect(screen.getByText(/una variable es un nombre asociado a un valor/i)).toBeVisible()
})

test('reveals a hint and an outline without executing code', async () => {
  const user = userEvent.setup()
  render(<App api={createApi()} />)
  await screen.findByRole('heading', { name: /variables, types, and operators/i })

  expect(screen.queryByText(/use \/\/ and %/i)).not.toBeInTheDocument()
  await user.click(screen.getByRole('button', { name: /show hint/i }))
  expect(screen.getByText(/use \/\/ and %/i)).toBeVisible()
  await user.click(screen.getByRole('button', { name: /show outline/i }))
  expect(screen.getByText(/17 \/\/ 5 = 3 and 17 % 5 = 2/i)).toBeVisible()
})

test('submits a quiz answer and shows bilingual feedback', async () => {
  const user = userEvent.setup()
  const api = createApi()
  const submit = vi.spyOn(api, 'submitAnswer')
  render(<App api={api} />)
  await screen.findByRole('heading', { name: /variables, types, and operators/i })

  await user.click(screen.getByRole('button', { name: '3' }))

  expect(submit).toHaveBeenCalledWith(1, '3')
  expect(await screen.findByText(/correct\. integer division keeps 3/i)).toBeVisible()
})

test('reads notebook chunks and exposes explicit pause and continue', async () => {
  const user = userEvent.setup()
  const api = createApi()
  const read = vi.spyOn(api, 'readText')
  const originalAudio = window.Audio
  class FakeAudio {
    onended: (() => void) | null = null
    onerror: (() => void) | null = null
    duration = 1
    play = vi.fn(async () => {})
    pause = vi.fn()
    constructor(public src: string) {}
  }
  // jsdom has no media implementation; the player is not the behavior under test.
  vi.stubGlobal('Audio', FakeAudio)
  vi.stubGlobal('URL', { ...URL, createObjectURL: () => 'blob:test', revokeObjectURL: () => {} })
  try {
    render(<App api={api} />)
    await screen.findByRole('heading', { name: /variables, types, and operators/i })
    await user.click(screen.getByRole('button', { name: /listen to notebook/i }))
    await waitFor(() => expect(read).toHaveBeenCalled())
    expect(read.mock.calls[0][0]).toMatch(/a variable is a name for a value/i)
    expect(screen.getByRole('button', { name: /pause/i })).toBeVisible()
    await user.click(screen.getByRole('button', { name: /pause/i }))
    expect(screen.getByRole('button', { name: /continue/i })).toBeVisible()
  } finally {
    vi.stubGlobal('Audio', originalAudio)
  }
})

test('sends a lesson-aware tutor hint and labels the scripted mode honestly', async () => {
  const user = userEvent.setup()
  const api = createApi()
  const send = vi.spyOn(api, 'sendTutorMessage')
  render(<App api={api} />)
  const tutor = await screen.findByRole('region', { name: /ringo ai tutor/i })

  expect(within(tutor).getByText(/scripted, not an llm/i)).toBeVisible()
  await user.click(within(tutor).getByRole('button', { name: /^hint$/i }))

  await waitFor(() => expect(send).toHaveBeenCalledWith(
    expect.any(String), 'en', 'beginner', 1, 'hint',
  ))
  expect(await within(tutor).findByText(/start with a small example/i)).toBeVisible()
})

test('shows the adaptive review queue and records a remembered item', async () => {
  const user = userEvent.setup()
  const api = createApi()
  const review = vi.spyOn(api, 'reviewActivity')
  render(<App api={api} />)
  const panel = await screen.findByRole('region', { name: /adaptive review/i })

  expect(within(panel).getByText(/variables, types, and operators/i)).toBeVisible()
  await user.click(within(panel).getByRole('button', { name: /i remembered it/i }))

  expect(review).toHaveBeenCalledWith(1, true)
  expect(await within(panel).findByText(/no reviews due/i)).toBeVisible()
})

test('keeps typing available when microphone capture is unsupported', async () => {
  const api = createApi()
  const transcribe = vi.spyOn(api, 'transcribeAudio')
  render(<App api={api} />)
  await userEvent.click(await screen.findByRole('button', { name: 'Use voice input' }))
  expect(transcribe).not.toHaveBeenCalled()
  const tutor = screen.getByRole('region', { name: /ringo ai tutor/i })
  expect(await within(tutor).findByRole('status')).toHaveTextContent(/on-device/i)
  expect(screen.getByRole('textbox', { name: /what would you/i })).toBeEnabled()
})

test('task form adds a study task to the visible plan', async () => {
  const user = userEvent.setup()
  render(<App api={createApi()} />)
  await screen.findByRole('heading', { name: /your learning route/i })

  await user.type(screen.getByLabelText(/new study task/i), 'Review loops')
  await user.click(screen.getByRole('button', { name: /add task/i }))

  expect(await screen.findByText('Review loops')).toBeVisible()
})

test('loads saved tutor turns when the workspace opens', async () => {
  const api = createApi()
  api.getTutorHistory = async () => [
    { role: 'user', content: 'Prior question' },
    { role: 'assistant', content: 'Prior answer' },
  ]
  render(<App api={api} />)

  const tutor = await screen.findByRole('region', { name: /ringo ai tutor/i })
  expect(within(tutor).getByText('Prior question')).toBeVisible()
  expect(within(tutor).getByText('Prior answer')).toBeVisible()
})

test('timed drill shows graduated hints only after an attempt', async () => {
  const user = userEvent.setup()
  const api = createApi()
  const submit = vi.spyOn(api, 'submitDrill')
  render(<App api={api} />)
  const panel = await screen.findByRole('region', { name: /timed drills/i })

  expect(within(panel).queryByText(/halve the range each step/i)).not.toBeInTheDocument()
  await user.click(await within(panel).findByRole('button', { name: /start timed drill/i }))
  await user.click(within(panel).getByRole('button', { name: 'O(log n)' }))
  await user.click(within(panel).getByRole('button', { name: /submit answer/i }))

  expect(submit).toHaveBeenCalledWith('alg-binary-search', 'O(log n)', expect.any(Number))
  expect(await within(panel).findByText(/halve the range each step/i)).toBeVisible()
  expect(within(panel).getByRole('button', { name: /next drill/i })).toBeVisible()
})

test('mock exam starts, scores, and exposes weak-topic remediation', async () => {
  const user = userEvent.setup()
  const api = createApi()
  const submit = vi.spyOn(api, 'submitExam')
  render(<App api={api} />)
  const panel = await screen.findByRole('region', { name: /mock exams/i })

  await user.click(await within(panel).findByRole('button', { name: /start exam/i }))
  expect(await within(panel).findByText(/family readiness mock exam/i)).toBeVisible()
  await user.click(within(panel).getByRole('button', { name: 'O(n)' }))
  await user.click(within(panel).getByRole('button', { name: /submit exam/i }))

  expect(submit).toHaveBeenCalledWith(7, [
    { drill_id: 'alg-binary-search', answer: 'O(n)' },
  ])
  expect(await within(panel).findByText('0%')).toBeVisible()
  expect(within(panel).getByText(/weak topics/i)).toBeVisible()
  expect(within(panel).getByRole('button', { name: /open lesson/i })).toBeVisible()
})

test('mock exam auto-submits when the countdown reaches zero', async () => {
  vi.useFakeTimers({ shouldAdvanceTime: true })
  try {
    const user = userEvent.setup({ advanceTimers: vi.advanceTimersByTime })
    const api = createApi()
    api.startExam = async () => ({ ...examStart, duration_minutes: 1 })
    const submit = vi.spyOn(api, 'submitExam')
    render(<App api={api} />)
    const panel = await screen.findByRole('region', { name: /mock exams/i })

    await user.click(await within(panel).findByRole('button', { name: /start exam/i }))
    expect(await within(panel).findByText(/family readiness mock exam/i)).toBeVisible()
    expect(within(panel).queryByText(/weak topics/i)).not.toBeInTheDocument()

    await act(async () => {
      vi.advanceTimersByTime(60_000)
    })

    await waitFor(() => expect(submit).toHaveBeenCalledTimes(1))
    expect(submit.mock.calls[0][1]).toEqual([
      { drill_id: 'alg-binary-search', answer: '' },
    ])
    expect(await within(panel).findByText('0%')).toBeVisible()
  } finally {
    vi.useRealTimers()
  }
})
