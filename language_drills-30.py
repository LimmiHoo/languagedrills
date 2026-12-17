# === Stage 30: Ключевые метрики ===
# Project: LanguageDrills
from collections import Counter


def compute_project_metrics(storage):
    """Return a dict of key project metrics derived from the storage."""
    words = storage.get_words()
    reviews = storage.get_reviews()
    total_words = len(words)
    total_reviews = len(reviews)
    due_reviews = sum(1 for r in reviews if r["next_review"] <= _today())
    new_words = sum(1 for w in words if w["is_new"])
    level_counter = Counter(w["level"] for w in words)
    most_common = level_counter.most_common(1)
    dominant_level = most_common[0][0] if most_common else None
    return {
        "total_words": total_words,
        "total_reviews": total_reviews,
        "due_reviews": due_reviews,
        "new_words": new_words,
        "dominant_level": dominant_level,
    }


def _today():
    from datetime import date
    return date.today()


def print_project_report(metrics):
    """Print the project metrics in a neat aligned format."""
    width = 18
    header = f"{'Metric':<{width}}  {'Value':>10}"
    print(header)
    print("-" * len(header))
    for key, value in metrics.items():
        label = key.replace("_", " ").title()
        value_str = str(value)
        if isinstance(value, dict):
            value_str = ", ".join(f"{k}={v}" for k, v in value.items())
        print(f"{label:<{width}}  {value_str:>10}")
    print()
