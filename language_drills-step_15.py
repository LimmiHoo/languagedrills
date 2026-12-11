# === Stage 15: Поиск дубликатов ===
# Project: LanguageDrills
import re
from datetime import date

# Normalization rules applied to every field before duplicate detection.
# Lowercasing plus diacritic stripping makes "Café" and "cafe" match.
DIACRITIC_MAP = {
    "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ñ": "n",
    "ç": "c", "â": "a", "ê": "e", "ô": "o", "ü": "u", "à": "a",
    "è": "e", "ì": "i", "ò": "o", "ù": "u", "ä": "a", "ö": "o", "ü": "u",
}


def _normalize_text(value):
    """Collapse internal whitespace, strip diacritics, lowercase."""
    if value is None:
        return ""
    text = re.sub(r"\s+", " ", str(value)).strip()
    text = "".join(DIACRITIC_MAP.get(ch, ch) for ch in text)
    return text.lower()


def normalize_word(word_word, word_language, word_level, next_review_date):
    """Return a stable signature for a word used to detect duplicates."""
    return (
        _normalize_text(word_word),
        _normalize_text(word_language),
        _normalize_text(word_level),
        _normalize_text(next_review_date),
    )


def find_duplicate_words(words):
    """
    Return a list of words that have at least one duplicate.
    The signature is compared case-insensitively and diacritic-insensitively.
    The original list order is preserved in the result.
    """
    seen_signatures = {}
    duplicates = []

    for word in words:
        signature = normalize_word(
            word.word, word.language, word.level, word.next_review_date
        )
        if signature in seen_signatures:
            duplicates.append(word)
        else:
            seen_signatures[signature] = word

    return duplicates


def remove_duplicate_words(words):
    """
    Return a new list containing only the first occurrence of each word,
    keeping the original order and ignoring duplicates.
    """
    seen_signatures = set()
    unique_words = []

    for word in words:
        signature = normalize_word(
            word.word, word.language, word.level, word.next_review_date
        )
        if signature not in seen_signatures:
            seen_signatures.add(signature)
            unique_words.append(word)

    return unique_words
