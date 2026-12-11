# === Stage 17: Статусы записей ===
# Project: LanguageDrills
from enum import Enum, auto


class WordStatus(Enum):
    NEW = auto()
    LEARNING = auto()
    REVIEW = auto()
    MASTERED = auto()
    BLOCKED = auto()


WORD_TRANSITIONS = {
    WordStatus.NEW: {WordStatus.LEARNING},
    WordStatus.LEARNING: {WordStatus.REVIEW, WordStatus.MASTERED, WordStatus.NEW},
    WordStatus.REVIEW: {WordStatus.REVIEW, WordStatus.MASTERED, WordStatus.LEARNING},
    WordStatus.MASTERED: {WordStatus.REVIEW, WordStatus.LEARNING},
    WordStatus.BLOCKED: {WordStatus.NEW},
}


def can_transition(from_status, to_status):
    return to_status in WORD_TRANSITIONS.get(from_status, set())


def next_statuses(status):
    return sorted(WORD_TRANSITIONS.get(status, set()), key=lambda s: s.value)


def is_terminal(status):
    return len(WORD_TRANSITIONS.get(status, set())) == 0


def status_name(status):
    return status.name
