# === Stage 46: Карточка записи ===
# Project: LanguageDrills
from datetime import date


class Word:
    def __init__(self, word, language, level, next_review=None):
        self.word = word
        self.language = language
        self.level = level
        self.next_review = next_review or date.today()

    def __repr__(self):
        return (
            f"Word(word={self.word!r}, language={self.language!r}, "
            f"level={self.level!r}, next_review={self.next_review})"
        )


class Review:
    def __init__(self, word, due, interval):
        self.word = word
        self.due = due
        self.interval = interval


def format_card(word):
    reviews = word.reviews
    if not reviews:
        reviews_str = "—"
    else:
        parts = [f"{r.due} (+{r.interval}d)" for r in reviews]
        reviews_str = " | ".join(parts)

    return (
        f"Word: {word.word}\n"
        f"Language: {word.language}\n"
        f"Level: {word.level}\n"
        f"Next review: {word.next_review}\n"
        f"Reviews: {reviews_str}"
    )


def build_word(word, reviews=None):
    return Word(word.word, word.language, word.level, word.next_review)
