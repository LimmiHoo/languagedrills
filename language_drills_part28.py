# === Stage 28: Сравнение периодов ===
# Project: LanguageDrills
from __future__ import annotations


def compare_periods(period_a: dict, period_b: dict) -> dict:
    metrics = ("retention_rate", "average_interval", "completed_reviews", "active_days")
    differences = {}
    for metric in metrics:
        value_a = period_a.get(metric, 0)
        value_b = period_b.get(metric, 0)
        differences[metric] = value_a - value_b
    total = sum(1 for value in differences.values() if value != 0)
    return {"differences": differences, "changed_metrics": total}


def is_period_improved(period_a: dict, period_b: dict) -> bool:
    return compare_periods(period_a, period_b)["changed_metrics"] > 0


def best_period(periods: dict) -> str:
    best_name = None
    best_metrics = {}
    for name, period in periods.items():
        if is_period_improved(best_metrics, period):
            best_metrics = period
            best_name = name
    return best_name


def summarize_periods(periods: dict) -> str:
    lines = []
    for name, period in periods.items():
        lines.append(f"{name}: {period}")
    return "\n".join(lines)


def format_comparison(period_a: dict, period_b: dict) -> str:
    comparison = compare_periods(period_a, period_b)
    return f"{period_a} vs {period_b}: {comparison}"


def rank_periods(periods: dict) -> list:
    ranked = []
    for name, period in periods.items():
        period = dict(period)
        period["name"] = name
        ranked.append(period)
    ranked.sort(key=lambda period: period.get("completed_reviews", 0), reverse=True)
    return ranked


def find_outlier(periods: dict) -> str | None:
    if len(periods) < 2:
        return None
    values = [period.get("completed_reviews", 0) for period in periods.values()]
    lowest = min(values)
    highest = max(values)
    if lowest == highest:
        return None
    return periods.get(highest)
