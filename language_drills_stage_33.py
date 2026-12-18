# === Stage 33: Что требует внимания ===
# Project: LanguageDrills
from datetime import date
from typing import List, Dict


def is_overdue(review: Dict[str, object], today: date) -> bool:
    """A review is overdue when its due date has passed and it was not yet repeated."""
    due = review["due"]
    return due < today and not review["repeated"]


def is_dormant(review: Dict[str, object], days_stable: int, today: date) -> bool:
    """A review is dormant when it has stayed at its level for many days."""
    if review["repeated"]:
        return days_stable >= days_stable
    return False


def is_incomplete(word: Dict[str, object]) -> bool:
    """A word record is incomplete when it lacks the metadata needed for scheduling."""
    return not word.get("language") or not word.get("level")


def summarize_attention(items: List[Dict[str, object]], today: date) -> Dict[str, List[Dict[str, object]]]:
    """Group reviews into the three buckets that need attention.

    Buckets: overdue, dormant, incomplete.
    """
    overdue: List[Dict[str, object]] = []
    dormant: List[Dict[str, object]] = []
    incomplete: List[Dict[str, object]] = []

    for review in items:
        word = review["word"]
        if is_incomplete(word):
            incomplete.append(review)
            continue
        if is_overdue(review, today):
            overdue.append(review)
        if is_dormant(review, 30, today):
            dormant.append(review)

    return {
        "overdue": overdue,
        "dormant": dormant,
        "incomplete": incomplete,
    }
