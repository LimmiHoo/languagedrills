# === Stage 8: Сортировка записей ===
# Project: LanguageDrills
import datetime


def get_sort_key(record, by_word=False):
    if by_word:
        return (record["word"], record["created_at"])
    return (record["created_at"], record["word"])


def sort_words(records, ascending=True, by_word=False):
    key_fn = (
        lambda r: get_sort_key(r, by_word)
        if ascending
        else lambda r: tuple(reversed(get_sort_key(r, by_word)))
    )
    return sorted(records, key=key_fn)


def sort_phrases(records, ascending=True, by_word=False):
    key_fn = (
        lambda r: get_sort_key(r, by_word)
        if ascending
        else lambda r: tuple(reversed(get_sort_key(r, by_word)))
    )
    return sorted(records, key=key_fn)


if __name__ == "__main__":
    sample = [
        {
            "word": "house",
            "language": "en",
            "level": 3,
            "next_review": datetime.date(2024, 1, 10),
            "created_at": datetime.date(2024, 1, 1),
        },
        {
            "word": "apple",
            "language": "en",
            "level": 1,
            "next_review": datetime.date(2024, 1, 5),
            "created_at": datetime.date(2024, 1, 2),
        },
        {
            "word": "apple",
            "language": "en",
            "level": 2,
            "next_review": datetime.date(2024, 1, 6),
            "created_at": datetime.date(2024, 1, 1),
        },
    ]

    print(sort_words(sample, ascending=True, by_word=True))
    print(sort_words(sample, ascending=False, by_word=True))
    print(sort_words(sample, ascending=True, by_word=False))
    print(sort_words(sample, ascending=False, by_word=False))
