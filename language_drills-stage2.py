# === Stage 2: Проверка полей ===
# Project: LanguageDrills
import datetime

WORD_FIELD = "word"
LANGUAGE_FIELD = "language"
LEVEL_FIELD = "level"
NEXT_DATE_FIELD = "next_date"

VALID_LEVELS = ("beginner", "intermediate", "advanced")

DEFAULT_LANGUAGE = "en"
DEFAULT_LEVEL = "beginner"


def normalize_level(raw):
    value = (raw or "").strip().lower()
    for option in VALID_LEVELS:
        if value == option:
            return option
    if value in ("e", "1"):
        return "beginner"
    if value in ("b", "2"):
        return "intermediate"
    if value in ("a", "3"):
        return "advanced"
    return None


def normalize_language(raw):
    value = (raw or "").strip().lower()
    if not value:
        return DEFAULT_LANGUAGE
    if value.startswith("ru"):
        return "ru"
    return "en"


def normalize_word(raw):
    value = (raw or "").strip()
    if not value:
        return value
    return " ".join(value.split())


def normalize_next_date(raw):
    if raw is None or raw == "":
        return None
    text = str(raw).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d/%m/%Y"):
        try:
            parsed = datetime.datetime.strptime(text, fmt).date()
            return parsed.isoformat()
        except ValueError:
            continue
    return None


def validate_word(word, language, level, next_date):
    errors = {}

    word_value = normalize_word(word)
    if not word_value:
        errors[WORD_FIELD] = "Word must not be empty."
    else:
        if len(word_value) > 100:
            errors[WORD_FIELD] = "Word must be at most 100 characters."

    language_value = normalize_language(language)
    if not language_value:
        errors[LANGUAGE_FIELD] = "Language must not be empty."
    else:
        if len(language_value) > 20:
            errors[LANGUAGE_FIELD] = "Language must be at most 20 characters."

    level_value = normalize_level(level)
    if not level_value:
        errors[LEVEL_FIELD] = "Level must be one of: beginner, intermediate, advanced."
    else:
        if len(level_value) > 20:
            errors[LEVEL_FIELD] = "Level must be at most 20 characters."

    next_date_value = normalize_next_date(next_date)
    if next_date_value is not None:
        try:
            date_object = datetime.datetime.strptime(next_date_value, "%Y-%m-%d").date()
        except ValueError:
            errors[NEXT_DATE_FIELD] = "Next date must be a valid calendar date."
        else:
            if date_object < datetime.date.today():
                errors[NEXT_DATE_FIELD] = "Next date must not be in the past."

    return errors
