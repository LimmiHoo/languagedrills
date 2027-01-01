# === Stage 66: Индексы по полям ===
# Project: LanguageDrills
from collections import defaultdict


def build_word_index(records):
    index = defaultdict(list)
    for record in records:
        index[record["word"]].append(record)
    return index


def build_language_index(records):
    index = defaultdict(list)
    for record in records:
        index[record["language"]].append(record)
    return index


def build_indexes(records):
    return build_word_index(records), build_language_index(records)


def get_by_word(word, index):
    return index.get(word, [])


def get_by_language(language, index):
    return index.get(language, [])


def get_by_word_and_language(word, language, index):
    return [record for record in index.get(word, []) if record["language"] == language]


def get_by_language_and_word(language, word, index):
    return [record for record in index.get(language, []) if record["word"] == word]


def get_by_language_and_level(language, level, index):
    return [
        record
        for record in index.get(language, [])
        if record.get("level") == level
    ]


def get_by_word_and_level(word, level, index):
    return [
        record
        for record in index.get(word, [])
        if record.get("level") == level
    ]


def get_by_language_and_next_date(language, next_date, index):
    return [
        record
        for record in index.get(language, [])
        if record.get("next_date") == next_date
    ]


def get_by_word_and_next_date(word, next_date, index):
    return [
        record
        for record in index.get(word, [])
        if record.get("next_date") == next_date
    ]
