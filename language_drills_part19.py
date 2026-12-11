# === Stage 19: Общая сводка ===
# Project: LanguageDrills
from collections import Counter


def summarize_words(words):
    total = len(words)
    by_language = Counter(word["language"] for word in words)
    fresh = sorted(
        (w for w in words if w.get("next_review_date")),
        key=lambda w: w["next_review_date"],
        reverse=True,
    )
    return {
        "total": total,
        "by_language": dict(by_language.most_common()),
        "latest": fresh[:10],
    }
