// Codex drafted the Academy HTTP client and connected the existing tutor history endpoint.
export type Language = 'en' | 'es'

export interface TutorTurn {
  role: 'user' | 'assistant'
  content: string
  metadata?: { language?: Language }
}

export type LocalizedText = Record<Language, string>

export interface Activity {
  id: number
  title: LocalizedText
  summary: LocalizedText
  prompt?: LocalizedText
  kind: 'lesson' | 'quiz'
  options: string[]
  completed: boolean
}

export interface Track {
  slug: string
  title: LocalizedText
  description: LocalizedText
  lesson_count: number
  completed_count: number
  activities: Activity[]
}

export interface Curriculum {
  tracks: Track[]
}

export interface Dashboard {
  completed_activities: number
  total_activities: number
  progress_percent: number
  active_tasks: number
  tutor_messages: number
}

export interface StudyTask {
  id: number
  title: string
  due_date: string | null
  completed: boolean
}

export interface AcademyApi {
  getCurriculum(): Promise<Curriculum>
  getDashboard(): Promise<Dashboard>
  getTasks(): Promise<StudyTask[]>
  getTutorHistory(): Promise<TutorTurn[]>
  readTutorReplyLocally(reply: string, signal: AbortSignal): Promise<Blob | null>
  dictationAvailable(language: Language, signal: AbortSignal): Promise<boolean>
  transcribeAudio(language: Language, pcm: ArrayBuffer, signal: AbortSignal): Promise<string>
  createTask(title: string, dueDate: string | null): Promise<StudyTask>
  completeActivity(activityId: number): Promise<{ completed: boolean }>
  sendTutorMessage(
    message: string,
    language: Language,
    level?: string,
  ): Promise<{ reply: string; provider: string }>
}

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const response = await fetch(url, {
    ...options,
    headers: { 'Content-Type': 'application/json', ...options?.headers },
  })
  if (!response.ok) {
    const detail = await response.json().catch(() => ({ detail: 'Request failed' }))
    throw new Error(typeof detail.detail === 'string' ? detail.detail : 'Request failed')
  }
  return response.json() as Promise<T>
}

export const academyApi: AcademyApi = {
  getCurriculum: () => request<Curriculum>('/api/curriculum'),
  getDashboard: () => request<Dashboard>('/api/dashboard'),
  getTasks: () => request<StudyTask[]>('/api/tasks'),
  getTutorHistory: () => request<TutorTurn[]>('/api/tutor/history'),
  readTutorReplyLocally: async (reply, signal) => {
    const response = await fetch('/api/voice/read-latest?output=host', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ reply }),
      signal,
    })
    if (!response.ok) throw new Error(`Local reader HTTP ${response.status}`)
    return response.status === 204 ? null : response.blob()
  },
  dictationAvailable: async (language, signal) =>
    (await request<{ available: boolean }>(`/api/voice/transcribe/${language}`, { signal })).available,
  transcribeAudio: async (language, pcm, signal) =>
    (await request<{ transcript: string }>(`/api/voice/transcribe/${language}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/octet-stream' },
      body: pcm,
      signal,
    })).transcript,
  createTask: (title, dueDate) =>
    request<StudyTask>('/api/tasks', {
      method: 'POST',
      body: JSON.stringify({ title, due_date: dueDate }),
    }),
  completeActivity: (activityId) =>
    request<{ completed: boolean }>(`/api/activities/${activityId}/complete`, {
      method: 'POST',
    }),
  sendTutorMessage: (message, language, level = 'beginner') =>
    request<{ reply: string; provider: string }>('/api/tutor/messages', {
      method: 'POST',
      body: JSON.stringify({ message, language, level }),
    }),
}
