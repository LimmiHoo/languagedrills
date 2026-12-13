# === Stage 21: Месячный отчёт ===
# Project: LanguageDrills
from collections import Counter
from datetime import datetime

MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]


def _days_in_month(year, month):
    if month == 12:
        next_month = datetime(year + 1, 1, 1)
    else:
        next_month = datetime(year, month + 1, 1)
    first_of_month = datetime(year, month, 1)
    return (next_month - first_of_month).days


def _days_in_previous_month(year, month):
    if month == 1:
        return _days_in_month(year - 1, 12)
    return _days_in_month(year, month - 1)


def monthly_report(records, start_date, end_date):
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    total_reviews = 0
    reviewed_words = set()
    daily_counts = Counter()
    word_activity = Counter()
    current = start
    while current <= end:
        for rec in records:
            rec_date = datetime.strptime(rec["date"], "%Y-%m-%d")
            if current <= rec_date <= end:
                total_reviews += 1
                reviewed_words.add(rec["word"])
                daily_counts[current.month] += 1
                word_activity[rec["word"]] += 1
        current += timedelta(days=1)
    if not word_activity:
        return None
    most_active = word_activity.most_common(3)
    total_words = len(reviewed_words)
    previous_month_length = _days_in_previous_month(start.year, start.month)
    previous_month_reviews = sum(
        1 for rec in records
        if datetime.strptime(rec["date"], "%Y-%m-%d").month == start.month - 1
    )
    if previous_month_length > 0:
        current_rate = total_reviews / previous_month_length
        previous_rate = previous_month_reviews / previous_month_length
    else:
        current_rate = previous_rate = 0.0
    change = round((current_rate - previous_rate) * 100, 1)
    return {
        "month": MONTH_NAMES[start.month - 1],
        "year": start.year,
        "total_reviews": total_reviews,
        "unique_words": total_words,
        "most_active_words": most_active,
        "average_per_day": round(current_rate, 2),
        "previous_month_reviews": previous_month_reviews,
        "previous_month_average": round(previous_rate, 2),
        "change_percent": change,
    }


def format_monthly_report(report):
    if report is None:
        return "No data for the selected period."
    line = (
        f"Month {report['month']} {report['year']}: "
        f"{report['total_reviews']} reviews, "
        f"{report['unique_words']} unique words."
    )
    if report["most_active_words"]:
        words = ", ".join(f"{word} ({count})" for word, count in report["most_active_words"])
        line += f" Most active: {words}."
    line += (
        f" Daily average {report['average_per_day']}, "
        f"previous month {report['previous_month_reviews']} "
        f"(avg {report['previous_month_average']}). "
        f"Change: {report['change_percent']}%."
    )
    return line
