# === Stage 14: Быстрые фильтры ===
# Project: LanguageDrills
from datetime import date, timedelta
from typing import List, Optional


def days_until(d: date, today: Optional[date] = None) -> int:
    if today is None:
        today = date.today()
    return (today - d).days


def due_today(records: List[dict], today: Optional[date] = None) -> List[dict]:
    return [r for r in records if days_until(r["next_due"], today) == 0]


def due_this_week(records: List[dict], today: Optional[date] = None) -> List[dict]:
    if today is None:
        today = date.today()
    end = today + timedelta(days=6)
    return [r for r in records if 0 <= days_until(r["next_due"], today) <= 6]


def overdue(records: List[dict], today: Optional[date] = None) -> List[dict]:
    return [r for r in records if days_until(r["next_due"], today) < 0]


def quick_filters(records: List[dict], today: Optional[date] = None) -> dict:
    return {
        "today": due_today(records, today),
        "this_week": due_this_week(records, today),
        "overdue": overdue(records, today),
    }
