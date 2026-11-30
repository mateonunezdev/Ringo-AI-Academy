import { FormEvent } from 'react'
import { ArrowUp, Mic, Sparkles, Volume2 } from 'lucide-react'

import type { Activity, Language, TutorMode, TutorTurn } from '../api'
import type { Copy } from '../copy'
import type { useVoice } from '../voice'

type Voice = ReturnType<typeof useVoice>

interface TutorPanelProps {
  activity: Activity
  language: Language
  copy: Copy
  voice: Voice
  turns: TutorTurn[]
  input: string
  busy: boolean
  onInput: (value: string) => void
  onSend: (event: FormEvent) => void
  onQuickAsk: (mode: TutorMode) => void
}

const modes: Array<{ mode: TutorMode; key: keyof Copy }> = [
  { mode: 'explain', key: 'tutorExplain' },
  { mode: 'example', key: 'tutorExample' },
  { mode: 'hint', key: 'tutorHintMode' },
  { mode: 'quiz', key: 'tutorQuiz' },
]

export default function TutorPanel({
  activity,
  language,
  copy,
  voice,
  turns,
  input,
  busy,
  onInput,
  onSend,
  onQuickAsk,
}: TutorPanelProps) {
  const lastReply = [...turns].reverse().find((turn) => turn.role === 'assistant')?.content
  const provider = [...turns].reverse().find((turn) => turn.role === 'assistant')?.metadata?.provider

  return (
    <section className="tutor-card" aria-label="Ringo AI Tutor">
      <div className="tutor-heading">
        <span className="tutor-orb" aria-hidden="true"><Sparkles size={18} /></span>
        <div>
          <h2>Ringo AI Tutor</h2>
          <p>{provider === 'ringo-http' ? copy.remote : copy.guided}</p>
        </div>
      </div>
      <p className="tutor-hint">{copy.tutorHint}</p>
      <p className="tutor-context"><strong>{copy.tutorContext}:</strong> {activity.title[language]}</p>
      <p className="scripted-notice">{copy.scriptedNotice}</p>

      <div className="tutor-modes" aria-label="Tutor modes">
        {modes.map((item) => (
          <button
            key={item.mode}
            type="button"
            className="mode-chip"
            disabled={busy}
            onClick={() => onQuickAsk(item.mode)}
          >
            {copy[item.key]}
          </button>
        ))}
      </div>

      <div className="conversation" aria-live="polite">
        {turns.map((turn, index) => (
          <p key={`${turn.role}-${index}`} className={`message ${turn.role}`}>
            {turn.content}
          </p>
        ))}
      </div>

      <form className="tutor-form" onSubmit={onSend}>
        <label className="sr-only" htmlFor="tutor-input">{copy.tutorPlaceholder}</label>
        <textarea
          id="tutor-input"
          value={input}
          onChange={(event) => onInput(event.target.value)}
          placeholder={copy.tutorPlaceholder}
          rows={3}
          maxLength={4000}
        />
        <div className="form-actions">
          <button
            type="button"
            className="icon-button"
            disabled={voice.reading || (voice.dictating && !voice.capturing)}
            title={copy.voiceConsent}
            onClick={voice.capturing ? voice.finish : () => void voice.start()}
            aria-label={voice.capturing ? copy.stopVoice : copy.voice}
          >
            <Mic size={18} />
          </button>
          {voice.dictating && (
            <button type="button" className="quiet-button" onClick={voice.cancel}>
              {copy.cancelVoice}
            </button>
          )}
          {lastReply && (
            <button
              type="button"
              className="icon-button"
              disabled={voice.dictating}
              onClick={voice.reading ? voice.stopReading : () => void voice.read(lastReply)}
              aria-label={voice.reading ? copy.stopReading : copy.listen}
            >
              <Volume2 size={18} />
            </button>
          )}
          <button className="send-button" disabled={!input.trim() || busy}>
            {copy.send} <ArrowUp size={16} />
          </button>
        </div>
      </form>
      {voice.status && <p className="tutor-hint" role="status">{voice.status}</p>}
    </section>
  )
}
