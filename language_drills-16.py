# === Stage 16: Слияние записей ===
# Project: LanguageDrills
import random


class WordField:
    """A single field of a word record, e.g. the word text or the language code."""

    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"WordField({self.value!r})"


def merge_records(record_a, record_b, fields):
    """
    Merge two word records by picking a winner for every field.

    record_a and record_b are dictionaries mapping field names to values.
    fields is an iterable of field names to consider.

    The winner is chosen randomly. This is the core of the merge operation.
    """
    merged = {}
    for field in fields:
        value_a = record_a.get(field)
        value_b = record_b.get(field)
        if value_a is None:
            merged[field] = value_b
        elif value_b is None:
            merged[field] = value_a
        else:
            merged[field] = random.choice([value_a, value_b])
    return merged


def merge_words(word_a, word_b, fields):
    """
    Merge two Word entities by combining their fields.

    word_a and word_b are Word instances. fields is an iterable of field names.
    Returns a new Word with a randomly chosen winner for each field.

    Example usage:
        merged = merge_words(word_a, word_b, ["word", "language", "level", "next_date"])
    """
    record_a = {field: getattr(word_a, field) for field in fields}
    record_b = {field: getattr(word_b, field) for field in fields}
    merged_record = merge_records(record_a, record_b, fields)
    return Word(**merged_record)


class Word:
    """A word record with fields for word, language, level, and next review date."""

    def __init__(self, word, language, level, next_date):
        self.word = word
        self.language = language
        self.level = level
        self.next_date = next_date

    def __repr__(self):
        return (
            f"Word(word={self.word!r}, language={self.language!r}, "
            f"level={self.level!r}, next_date={self.next_date!r})"
        )


if __name__ == "__main__":
    word_a = Word("apple", "en", 1, "2025-01-10")
    word_b = Word("manzana", "es", 2, "2025-01-15")
    fields = ["word", "language", "level", "next_date"]
    merged = merge_words(word_a, word_b, fields)
    print(merged)
