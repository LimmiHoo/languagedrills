# === Stage 18: Смена статуса ===
# Project: LanguageDrills
from datetime import date


class StatusTransitionError(Exception):
    """Raised when a requested status change is not allowed."""


class Word:
    """A single vocabulary item with a learnable status."""

    def __init__(self, word, language, level):
        self.word = word
        self.language = language
        self.level = level
        self.status = "new"
        self.next_review = None
        self.last_change_reason = None

    def change_status(self, new_status, reason):
        """Move this word to a new status, recording why.

        Only transitions defined in _ALLOWED_TRANSITIONS are accepted.
        The reason is stored on the word for later inspection.
        """
        if new_status not in self._ALLOWED_TRANSITIONS.get(self.status, []):
            raise StatusTransitionError(
                "Cannot move '%s' from '%s' to '%s'"
                % (self.word, self.status, new_status)
            )
        self.status = new_status
        self.last_change_reason = reason
        return self


class LanguageDrills:
    """In-memory store of words and their status transitions."""

    def __init__(self):
        self.words = {}

    def add_word(self, word, language, level):
        """Register a word, keeping one entry per unique identity."""
        key = (word, language, level)
        self.words[key] = Word(word, language, level)

    def get_word(self, word, language, level):
        """Return the word object for a given identity or None."""
        return self.words.get((word, language, level))

    def transition(self, word, language, level, new_status, reason):
        """Change a word's status through the store, validating the step."""
        target = self.get_word(word, language, level)
        if target is None:
            raise KeyError(
                "No word '%s' in language '%s' at level '%s'"
                % (word, language, level)
            )
        target.change_status(new_status, reason)
        return target
