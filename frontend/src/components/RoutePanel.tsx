import { BookOpen, Check, FlaskConical, Route, Timer } from 'lucide-react'

import type { Curriculum, Language, Track } from '../api'
import type { Copy } from '../copy'

interface RoutePanelProps {
  curriculum: Curriculum
  language: Language
  copy: Copy
  selectedTrackSlug: string
  onSelectTrack: (track: Track) => void
}

function groupTracks(tracks: Track[], mode: Track['mode']) {
  return tracks.filter((track) => track.mode === mode)
}

export default function RoutePanel({
  curriculum,
  language,
  copy,
  selectedTrackSlug,
  onSelectTrack,
}: RoutePanelProps) {
  const groups: Array<{ mode: Track['mode']; label: string; icon: typeof Route }> = [
    { mode: 'bootcamp', label: copy.bootcamp, icon: Timer },
    { mode: 'track', label: copy.longTerm, icon: Route },
    { mode: 'lab', label: copy.labs, icon: FlaskConical },
  ]

  return (
    <nav className="route-panel" aria-labelledby="route-title">
      <div className="panel-heading">
        <p className="section-kicker"><BookOpen size={17} /> Ringo Coding Academy</p>
        <h1 id="route-title">{copy.route}</h1>
        <p>{copy.routeHint}</p>
      </div>
      {groups.map((group) => {
        const tracks = groupTracks(curriculum.tracks, group.mode)
        if (tracks.length === 0) return null
        const Icon = group.icon
        return (
          <section key={group.mode} className="route-section" aria-label={group.label}>
            <h2 className="route-section-title"><Icon size={15} /> {group.label}</h2>
            <div className="route-list">
              {tracks.map((track) => {
                const active = track.slug === selectedTrackSlug
                const complete = track.lesson_count > 0 && track.completed_count === track.lesson_count
                return (
                  <button
                    key={track.slug}
                    className={`route-node ${active ? 'active' : ''}`}
                    onClick={() => onSelectTrack(track)}
                    aria-current={active ? 'step' : undefined}
                  >
                    <span className="route-dot" aria-hidden="true">
                      {complete ? <Check size={14} /> : track.day ?? (track.completed_count || '·')}
                    </span>
                    <span>
                      <strong>{track.title[language]}</strong>
                      <small>{track.description[language]}</small>
                      <small className="route-progress">
                        {track.completed_count}/{track.lesson_count}
                      </small>
                    </span>
                  </button>
                )
              })}
            </div>
          </section>
        )
      })}
    </nav>
  )
}
