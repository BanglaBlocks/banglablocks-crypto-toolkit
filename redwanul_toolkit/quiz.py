"""Beginner quiz mode: learn the glossary by answering, not just reading.

Questions are generated from the glossary itself, so the quiz can never
drift out of sync with the definitions it teaches. A fixed seed makes a
quiz reproducible - useful for teachers and for tests.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from .glossary import TERMS, Term

__all__ = ["Question", "make_quiz", "grade"]


@dataclass(frozen=True)
class Question:
    """One multiple-choice question built from a glossary term."""

    prompt: str
    options: tuple[str, ...]
    answer_index: int
    term_name: str


def make_quiz(count: int = 5, *, seed: int | None = None,
              category: str | None = None) -> list[Question]:
    """Build *count* questions: definition given, pick the right term.

    >>> quiz = make_quiz(3, seed=42)
    >>> len(quiz), all(len(q.options) == 4 for q in quiz)
    (3, True)
    >>> all(q.options[q.answer_index] == q.term_name for q in quiz)
    True
    """
    pool: list[Term] = [t for t in TERMS if category is None or t.category == category]
    if count < 1:
        raise ValueError("count must be at least 1")
    if count > len(pool):
        raise ValueError(f"only {len(pool)} terms available, asked for {count}")
    rng = random.Random(seed)
    chosen = rng.sample(pool, count)
    questions: list[Question] = []
    for term in chosen:
        wrong = rng.sample([t for t in pool if t.name != term.name], 3)
        options = [term.name] + [t.name for t in wrong]
        rng.shuffle(options)
        questions.append(
            Question(
                prompt=f"Which term means: {term.english}",
                options=tuple(options),
                answer_index=options.index(term.name),
                term_name=term.name,
            )
        )
    return questions


def grade(questions: list[Question], answers: list[int]) -> tuple[int, int]:
    """Return ``(correct, total)`` for 0-based *answers*.

    >>> quiz = make_quiz(2, seed=1)
    >>> grade(quiz, [q.answer_index for q in quiz])
    (2, 2)
    """
    if len(answers) != len(questions):
        raise ValueError("answers must match the number of questions")
    correct = sum(1 for q, a in zip(questions, answers) if a == q.answer_index)
    return correct, len(questions)
