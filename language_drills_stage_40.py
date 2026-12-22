# === Stage 40: Загрузка из файла ===
# Project: LanguageDrills
import json
import os
import datetime


STATE_FILE = "languagedrills_state.json"


def _normalize(raw):
    if not isinstance(raw, dict):
        return {}
    normalized = {}
    for key in ("words", "phrases", "lessons"):
        if not isinstance(raw.get(key), list):
            normalized[key] = []
            continue
        section = []
        for item in raw[key]:
            if not isinstance(item, dict):
                continue
            word = item.get("word", "")
            language = item.get("language", "")
            level = item.get("level", "")
            next_date = item.get("next_date")
            entry = {
                "word": word if isinstance(word, str) else "",
                "language": language if isinstance(language, str) else "",
                "level": level if isinstance(level, str) else "",
            }
            if isinstance(next_date, datetime.datetime):
                entry["next_date"] = next_date
            else:
                entry["next_date"] = None
            section.append(entry)
        normalized[key] = section
    return normalized


def load_state(path=STATE_FILE):
    """Load the spaced-repetition state, repairing a damaged or missing file.

    Returns a dict with three lists (words, phrases, lessons). Each word entry
    has 'word', 'language', 'level', and 'next_date' (a datetime or None).
    """
    if not os.path.exists(path):
        return {"words": [], "phrases": [], "lessons": []}
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
    except (OSError, ValueError):
        return {"words": [], "phrases": [], "lessons": []}
    return _normalize(raw)


def save_state(state, path=STATE_FILE):
    """Persist the state to disk as pretty-printed JSON."""
    try:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(state, handle, ensure_ascii=False, indent=2)
    except OSError:
        pass


def advance_next_dates(state, days=1):
    """Shift every scheduled 'next_date' forward by the given number of days."""
    delta = datetime.timedelta(days=days)
    for bucket in ("words", "phrases", "lessons"):
        for entry in state.get(bucket, []):
            current = entry.get("next_date")
            if current is not None:
                entry["next_date"] = current + delta
