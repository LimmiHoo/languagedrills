# === Stage 51: Разбор чисел и дат ===
# Project: LanguageDrills
import datetime

def parse_number(text):
    """Parse an integer from a string, returning None on failure."""
    if text is None:
        return None
    cleaned = text.strip()
    if not cleaned:
        return None
    if any(ch.isalpha() for ch in cleaned):
        raise ValueError(f"Number string contains letters: {text!r}")
    try:
        return int(cleaned)
    except ValueError:
        raise ValueError(f"Could not parse number from {text!r}")


def parse_date(text):
    """Parse an ISO date string into a datetime.date, returning None on failure."""
    if text is None:
        return None
    cleaned = text.strip()
    if not cleaned:
        return None
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d"):
        try:
            return datetime.datetime.strptime(cleaned, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Could not parse date from {text!r}")


def safe_parse_number(text):
    """Parse a number string, returning None instead of raising on failure."""
    try:
        return parse_number(text)
    except ValueError:
        return None


def safe_parse_date(text):
    """Parse a date string, returning None instead of raising on failure."""
    try:
        return parse_date(text)
    except ValueError:
        return None
