// Codex drafted the Academy HTTP client and connected tutor, review, and voice.
export type Language = 'en' | 'es'

export interface LocalizedText {
  en: string
  es: string
}

export interface LocalizedList {
  en: string[]
  es: string[]
}

export interface TutorTurn {
  role: 'user' | 'assistant'
  content: string
  metadata?: { language?: Language; provider?: string; mode?: TutorMode }
}

export type TutorMode = 'auto' | 'explain' | 'example' | 'hint' | 'quiz'

export interface Concept {
  term: LocalizedText
  body: LocalizedText
}

export interface Example {
  title: LocalizedText
  language: string
  code: string
  explanation: LocalizedText
}

export interface NotebookChunk {
  title: LocalizedText
  text: LocalizedText
}

export interface Exercise {
  prompt: LocalizedText
  hint: LocalizedText
  outline: LocalizedText
}

export interface Quiz {
  question: LocalizedText
  options: LocalizedText[]
  feedback: { correct: LocalizedText; incorrect: LocalizedText }
}

export interface ReviewCard {
  prompt: LocalizedText
  answer: LocalizedText
}

export interface LessonContent {
  objectives: LocalizedList
  explanation: LocalizedText
  concepts: Concept[]
  examples: Example[]
  notebook: NotebookChunk[]
  exercises: Exercise[]
  quiz: Quiz
  mistakes: LocalizedList
  tips: LocalizedList
  review: ReviewCard[]
}

export interface Activity {
  id: number
  slug: string | null
  title: LocalizedText
  summary: LocalizedText
  prompt?: LocalizedText
  kind: 'lesson' | 'quiz'
  day: number | null
  estimated_minutes: number
  options: string[]
  completed: boolean
  content: LessonContent
}

export interface Track {
  slug: string
  mode: 'bootcamp' | 'track' | 'lab'
  day: number | null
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
  review_due: number
}

export interface StudyTask {
  id: number
  title: string
  due_date: string | null
  completed: boolean
}

export interface ReviewItem {
  activity_id: number
  slug: string
  title: LocalizedText
  due_at: string
  interval_days: number
  lapses: number
}

export interface ReviewQueue {
  due: ReviewItem[]
  upcoming: ReviewItem[]
  total_due: number
}

export interface Drill {
  id: string
  topic: 'logic' | 'algorithm' | 'sql'
  difficulty: string
  seconds: number
  prompt: LocalizedText
  options: LocalizedText[]
  lesson_slug: string
}

export interface DrillResult {
  drill_id: string
  correct: boolean
  attempt_count: number
  hints: LocalizedText[]
  explanation: LocalizedText | null
  correct_option: LocalizedText | null
}

export interface DrillTopicSummary {
  topic: string
  label: LocalizedText
  attempts: number
  correct: number
  accuracy: number
  lesson_slugs: string[]
}

export interface DrillSummary {
  attempts: number
  topics: DrillTopicSummary[]
  weak_topics: DrillTopicSummary[]
}

export interface ExamSection {
  topic: string
  label: LocalizedText
}

export interface ExamSummary {
  id: string
  title: LocalizedText
  description: LocalizedText
  duration_minutes: number
  pass_score: number
  question_count: number
  sections: ExamSection[]
}

export interface ExamStart {
  attempt_id: number
  exam_id: string
  title: LocalizedText
  description: LocalizedText
  started_at: string
  expires_at: string
  duration_minutes: number
  pass_score: number
  sections: ExamSection[]
  questions: Drill[]
}

export interface ExamReviewItem {
  drill_id: string
  topic: string
  question: LocalizedText
  selected: string
  correct: boolean
  correct_option: LocalizedText
  explanation: LocalizedText
  lesson_slug: string
}

export interface ExamResult {
  attempt_id: number
  exam_id: string
  title: LocalizedText
  started_at: string
  expires_at: string
  submitted_at: string | null
  score: number
  max_score: number
  percentage: number
  passed: boolean
  rubric: {
    pass_score: number
    passed: boolean
    sections: Array<{ topic: string; label: LocalizedText; correct: number; total: number }>
  }
  answers: Record<string, string>
  review: ExamReviewItem[]
  weak_topics: Array<{
    topic: string
    label: LocalizedText
    wrong: number
    lesson_slugs: string[]
  }>
  duration_seconds: number | null
  timed_out: boolean
}

export interface ExamHistory {
  attempts: Array<{
    attempt_id: number
    exam_id: string
    title: LocalizedText
    started_at: string
    submitted_at: string
    score: number
    max_score: number
    percentage: number
  }>
}

export interface QuizResult {
  correct: boolean
  completed: boolean
  feedback: LocalizedText
  explanation: LocalizedText
}

export interface AcademyApi {
  getCurriculum(): Promise<Curriculum>
  getDashboard(): Promise<Dashboard>
  getTasks(): Promise<StudyTask[]>
  getTutorHistory(): Promise<TutorTurn[]>
  getReview(): Promise<ReviewQueue>
  getDrills(topic: 'logic' | 'algorithm' | 'sql', limit?: number): Promise<{
    drills: Drill[]
    topics: Array<{ id: string; label: LocalizedText }>
  }>
  submitDrill(drillId: string, answer: string, elapsedSeconds: number): Promise<DrillResult>
  getDrillSummary(): Promise<DrillSummary>
  getExams(): Promise<{ exams: ExamSummary[] }>
  startExam(examId: string): Promise<ExamStart>
  submitExam(
    attemptId: number,
    answers: Array<{ drill_id: string; answer: string }>,
  ): Promise<ExamResult>
  getExamAttempt(attemptId: number): Promise<ExamResult>
  getExamAttempts(): Promise<ExamHistory>
  readTutorReplyLocally(reply: string, signal: AbortSignal): Promise<Blob | null>
  readText(text: string, language: Language, signal: AbortSignal): Promise<Blob | null>
  dictationAvailable(language: Language, signal: AbortSignal): Promise<boolean>
  transcribeAudio(language: Language, pcm: ArrayBuffer, signal: AbortSignal): Promise<string>
  createTask(title: string, dueDate: string | null): Promise<StudyTask>
  completeActivity(activityId: number): Promise<{ completed: boolean }>
  submitAnswer(activityId: number, answer: string): Promise<QuizResult>
  reviewActivity(activityId: number, remembered: boolean): Promise<{
    activity_id: number
    remembered: boolean
    due_at: string
    interval_days: number
  }>
  sendTutorMessage(
    message: string,
    language: Language,
    level?: string,
    activityId?: number | null,
    mode?: TutorMode,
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
  getReview: () => request<ReviewQueue>('/api/review'),
  getDrills: (topic, limit = 8) =>
    request<{
      drills: Drill[]
      topics: Array<{ id: string; label: LocalizedText }>
    }>(`/api/drills?topic=${topic}&limit=${limit}`),
  submitDrill: (drillId, answer, elapsedSeconds) =>
    request<DrillResult>(`/api/drills/${drillId}/submit`, {
      method: 'POST',
      body: JSON.stringify({ answer, elapsed_seconds: elapsedSeconds }),
    }),
  getDrillSummary: () => request<DrillSummary>('/api/drills/summary'),
  getExams: () => request<{ exams: ExamSummary[] }>('/api/exams'),
  startExam: (examId) =>
    request<ExamStart>(`/api/exams/${examId}/start`, { method: 'POST' }),
  submitExam: (attemptId, answers) =>
    request<ExamResult>(`/api/exams/attempts/${attemptId}/submit`, {
      method: 'POST',
      body: JSON.stringify({ answers }),
    }),
  getExamAttempt: (attemptId) => request<ExamResult>(`/api/exams/attempts/${attemptId}`),
  getExamAttempts: () => request<ExamHistory>('/api/exams/attempts'),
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
  readText: async (text, language, signal) => {
    const response = await fetch('/api/voice/read', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, language }),
      signal,
    })
    if (!response.ok) throw new Error(`Local reader HTTP ${response.status}`)
    return response.blob()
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
  submitAnswer: (activityId, answer) =>
    request<QuizResult>(`/api/activities/${activityId}/submit`, {
      method: 'POST',
      body: JSON.stringify({ answer }),
    }),
  reviewActivity: (activityId, remembered) =>
    request<{
      activity_id: number
      remembered: boolean
      due_at: string
      interval_days: number
    }>(`/api/review/${activityId}`, {
      method: 'POST',
      body: JSON.stringify({ remembered }),
    }),
  sendTutorMessage: (message, language, level = 'beginner', activityId = null, mode = 'auto') =>
    request<{ reply: string; provider: string }>('/api/tutor/messages', {
      method: 'POST',
      body: JSON.stringify({
        message,
        language,
        level,
        activity_id: activityId,
        mode,
      }),
    }),
}
