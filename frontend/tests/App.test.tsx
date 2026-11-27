import { render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { vi } from 'vitest'

import App from '../src/App'
import type { AcademyApi } from '../src/api'

const curriculum = {
  tracks: [
    {
      slug: 'python',
      title: { en: 'Python', es: 'Python' },
      description: { en: 'Readable foundations', es: 'Fundamentos legibles' },
      lesson_count: 1,
      completed_count: 0,
      activities: [
        {
          id: 1,
          title: { en: 'Loop lab', es: 'Laboratorio de bucles' },
          summary: { en: 'Practice iteration', es: 'Practica iteración' },
          kind: 'lesson' as const,
          options: [],
          completed: false,
        },
      ],
    },
  ],
}

function createApi(): AcademyApi {
  return {
    getCurriculum: async () => curriculum,
    getDashboard: async () => ({
      completed_activities: 0,
      total_activities: 1,
      progress_percent: 0,
      active_tasks: 0,
      tutor_messages: 0,
    }),
    getTasks: async () => [],
    getTutorHistory: async () => [],
    readTutorReplyLocally: async () => {},
    createTask: async (title, dueDate) => ({
      id: 1,
      title,
      due_date: dueDate,
      completed: false,
    }),
    completeActivity: async () => ({ completed: true }),
    sendTutorMessage: async () => ({
      reply: 'A loop repeats a block while a condition or sequence guides it.',
      provider: 'local-guided',
    }),
  }
}

test('renders real progress and the curriculum as navigable controls', async () => {
  render(<App api={createApi()} />)

  expect(await screen.findByRole('heading', { name: /your learning route/i })).toBeVisible()
  expect(screen.getByText('0%')).toBeVisible()
  expect(screen.getByRole('button', { name: /python/i })).toBeEnabled()
  expect(screen.getByRole('button', { name: /loop lab/i })).toBeEnabled()
})

test('switches the interface language without losing the current activity', async () => {
  const user = userEvent.setup()
  render(<App api={createApi()} />)
  await screen.findByRole('heading', { name: 'Loop lab' })

  await user.click(screen.getByRole('button', { name: /español/i }))

  expect(screen.getByRole('heading', { name: /tu ruta de aprendizaje/i })).toBeVisible()
  expect(screen.getByRole('button', { name: /laboratorio de bucles/i })).toBeVisible()
})

test('local tutor shows its provider and appends the reply', async () => {
  const user = userEvent.setup()
  render(<App api={createApi()} />)
  const tutor = await screen.findByRole('region', { name: /ringo ai tutor/i })

  await user.type(within(tutor).getByRole('textbox'), 'Explain loops')
  await user.click(within(tutor).getByRole('button', { name: /send/i }))

  expect(await within(tutor).findByText(/a loop repeats/i)).toBeVisible()
  expect(within(tutor).getByText(/local guided mode/i)).toBeVisible()
})

test('loads saved tutor turns when the workspace opens', async () => {
  // Codex drafted this regression test for the existing history endpoint.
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

test('uses the local reader when the browser has no local voices', async () => {
  const api = createApi()
  api.getTutorHistory = async () => [{ role: 'assistant', content: 'Prior answer' }]
  const read = vi.spyOn(api, 'readTutorReplyLocally')
  vi.stubGlobal('speechSynthesis', { getVoices: () => [] })
  try {
    render(<App api={api} />)
    await userEvent.click(await screen.findByRole('button', { name: 'Listen to reply' }))
    expect(read).toHaveBeenCalledOnce()
  } finally {
    vi.unstubAllGlobals()
  }
})

test('does not start recognition if the browser cannot guarantee local processing', async () => {
  const start = vi.fn()
  vi.stubGlobal('SpeechRecognition', class { start = start })
  try {
    render(<App api={createApi()} />)
    await userEvent.click(await screen.findByRole('button', { name: 'Use voice input' }))
    expect(start).not.toHaveBeenCalled()
    expect(await screen.findByRole('status')).toHaveTextContent(/on-device/i)
  } finally {
    vi.unstubAllGlobals()
  }
})

test('task form adds a study task to the visible plan', async () => {
  const user = userEvent.setup()
  render(<App api={createApi()} />)
  await screen.findByRole('heading', { name: /your learning route/i })

  await user.type(screen.getByLabelText(/new study task/i), 'Review loops')
  await user.click(screen.getByRole('button', { name: /add task/i }))

  expect(await screen.findByText('Review loops')).toBeVisible()
})
