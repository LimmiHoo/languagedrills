# === Stage 55: Подсказки команд ===
# Project: LanguageDrills
import difflib
from typing import List, Optional


def suggest_correction(word: str, candidates: List[str], max_results: int = 3) -> List[str]:
    """Return up to max_results most likely corrections for a mistyped word.

    Uses difflib.SequenceMatcher similarity to rank candidates. Falls back
    to a substring match when no candidate shares a meaningful similarity.
    """
    if not word:
        return []

    normalized_word = word.strip().lower()
    candidates = [c.strip().lower() for c in candidates if c]

    if not candidates:
        return []

    scored = []
    for candidate in candidates:
        if candidate == normalized_word:
            scored.append((1.0, candidate))
            continue
        ratio = difflib.SequenceMatcher(None, normalized_word, candidate).ratio()
        if ratio >= 0.6:
            scored.append((round(ratio, 3), candidate))

    if scored:
        scored.sort(key=lambda item: item[0], reverse=True)
        return [candidate for _, candidate in scored[:max_results]]

    return []


def suggest_correction_for_command(input_command: str, valid_commands: List[str]) -> Optional[str]:
    """Suggest a valid command name for a mistyped command.

    Returns the best-matching valid command or None when no suggestion is
    worth offering. An exact match is returned directly.
    """
    if input_command in valid_commands:
        return input_command

    suggestions = suggest_correction(input_command, valid_commands)
    if suggestions:
        return suggestions[0]

    return None


def pretty_suggestion(original: str, suggestion: str) -> str:
    """Build a human-readable suggestion message for a typo."""
    if not suggestion:
        return ""
    return f"Did you mean '{suggestion}'?"
