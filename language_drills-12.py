# === Stage 12: Группировка ===
# Project: LanguageDrills
from collections import Counter


def group_words_by_language(words):
    counts = Counter(word["language"] for word in words)
    return {language: count for language, count in counts.most_common()}


def group_words_by_language_verbose(words):
    groups = {}
    for word in words:
        language = word["language"]
        groups.setdefault(language, []).append(word["word"])
    return groups


def total_words(words):
    return sum(group_words_by_language(words).values())


def language_ranking(words):
    counts = group_words_by_language(words)
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [(language, count, rank) for rank, (language, count) in enumerate(ordered, start=1)]


def filter_by_language(words, language):
    return [word for word in words if word["language"] == language]
