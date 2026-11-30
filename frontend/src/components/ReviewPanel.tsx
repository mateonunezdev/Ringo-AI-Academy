import { Check, RotateCcw } from 'lucide-react'

import type { Language, ReviewQueue } from '../api'
import type { Copy } from '../copy'

interface ReviewPanelProps {
  review: ReviewQueue
  language: Language
  copy: Copy
  onReview: (activityId: number, remembered: boolean) => Promise<void>
  onOpen: (activityId: number) => void
}

export default function ReviewPanel({
  review,
  language,
  copy,
  onReview,
  onOpen,
}: ReviewPanelProps) {
  return (
    <section className="review-panel" aria-label={copy.review}>
      <div className="review-heading">
        <h2>{copy.review}</h2>
        <span>{review.total_due}</span>
      </div>
      <p className="section-note">{copy.reviewHint}</p>
      {review.due.length === 0 && <p className="empty-state">{copy.noReview}</p>}
      <ul className="review-list">
        {review.due.map((item) => (
          <li key={item.activity_id} className="review-item">
            <button className="review-title" onClick={() => onOpen(item.activity_id)}>
              {item.title[language]}
            </button>
            <div className="review-actions">
              <button
                type="button"
                className="quiet-button"
                onClick={() => void onReview(item.activity_id, true)}
              >
                <Check size={15} /> {copy.reviewRemembered}
              </button>
              <button
                type="button"
                className="quiet-button"
                onClick={() => void onReview(item.activity_id, false)}
              >
                <RotateCcw size={15} /> {copy.reviewAgain}
              </button>
            </div>
          </li>
        ))}
      </ul>
      {review.upcoming.length > 0 && (
        <div className="review-upcoming">
          <h3>{copy.upcomingReview}</h3>
          <ul>
            {review.upcoming.map((item) => (
              <li key={item.activity_id}>{item.title[language]}</li>
            ))}
          </ul>
        </div>
      )}
    </section>
  )
}
