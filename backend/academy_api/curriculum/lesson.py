"""Compact builders for the bilingual Education 2.0 lesson format."""

from __future__ import annotations

from typing import Any

from .tracks import L


def concept(term_en: str, term_es: str, body_en: str, body_es: str) -> dict[str, Any]:
    return {"term": L(term_en, term_es), "body": L(body_en, body_es)}


def example(
    title_en: str,
    title_es: str,
    language: str,
    code: str,
    explanation_en: str,
    explanation_es: str,
) -> dict[str, Any]:
    return {
        "title": L(title_en, title_es),
        "language": language,
        "code": code,
        "explanation": L(explanation_en, explanation_es),
    }


def notebook(title_en: str, title_es: str, text_en: str, text_es: str) -> dict[str, Any]:
    return {"title": L(title_en, title_es), "text": L(text_en, text_es)}


def exercise(
    prompt_en: str,
    prompt_es: str,
    hint_en: str,
    hint_es: str,
    outline_en: str,
    outline_es: str,
) -> dict[str, Any]:
    return {
        "prompt": L(prompt_en, prompt_es),
        "hint": L(hint_en, hint_es),
        "outline": L(outline_en, outline_es),
    }


def quiz(
    question_en: str,
    question_es: str,
    options: list[tuple[str, str]],
    correct_index: int,
    correct_en: str,
    correct_es: str,
    incorrect_en: str,
    incorrect_es: str,
) -> dict[str, Any]:
    return {
        "question": L(question_en, question_es),
        "options": [L(en, es) for en, es in options],
        "correct_index": correct_index,
        "feedback": {
            "correct": L(correct_en, correct_es),
            "incorrect": L(incorrect_en, incorrect_es),
        },
    }


def review_card(prompt_en: str, prompt_es: str, answer_en: str, answer_es: str) -> dict[str, Any]:
    return {"prompt": L(prompt_en, prompt_es), "answer": L(answer_en, answer_es)}


def lesson(
    *,
    slug: str,
    track_slug: str,
    day: int,
    position: int,
    minutes: int,
    title_en: str,
    title_es: str,
    summary_en: str,
    summary_es: str,
    objectives_en: list[str],
    objectives_es: list[str],
    explanation_en: str,
    explanation_es: str,
    concepts: list[dict[str, Any]],
    examples: list[dict[str, Any]],
    notebook_chunks: list[dict[str, Any]],
    exercises: list[dict[str, Any]],
    quiz_data: dict[str, Any],
    mistakes_en: list[str],
    mistakes_es: list[str],
    tips_en: list[str],
    tips_es: list[str],
    review: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "slug": slug,
        "track_slug": track_slug,
        "day": day,
        "position": position,
        "estimated_minutes": minutes,
        "title": L(title_en, title_es),
        "summary": L(summary_en, summary_es),
        "content": {
            "objectives": {"en": objectives_en, "es": objectives_es},
            "explanation": L(explanation_en, explanation_es),
            "concepts": concepts,
            "examples": examples,
            "notebook": notebook_chunks,
            "exercises": exercises,
            "quiz": quiz_data,
            "mistakes": {"en": mistakes_en, "es": mistakes_es},
            "tips": {"en": tips_en, "es": tips_es},
            "review": review,
        },
    }
