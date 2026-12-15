# === Stage 27: Прогноз сроков ===
# Project: LanguageDrills
from datetime import datetime, timedelta


def _parse_date(value):
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    return datetime.strptime(value, "%Y-%m-%d")


def _format_date(value):
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d")
    return value


def next_interval(day_numbers):
    return next((n for n in day_numbers if n > 0), 0)


def _days_until(target, today=None):
    if today is None:
        today = datetime.now()
    return (target - today).days


def _clamp(value, low, high):
    return max(low, min(high, value))


def predict_next_review_word(word, today=None):
    intervals = [next_interval(d) for d in word.get("intervals", [])]
    if not intervals:
        return {"next_interval": 0, "next_date": None}

    last_interval = intervals[-1]
    last_date = _parse_date(word.get("last_review_date"))

    if last_date is None:
        return {
            "next_interval": last_interval,
            "next_date": _format_date(
                last_date + timedelta(days=last_interval) if last_date else None
            ),
        }

    if _days_until(last_date, today) > 0:
        return {
            "next_interval": last_interval,
            "next_date": _format_date(last_date + timedelta(days=last_interval)),
        }

    next_interval_value = last_interval * 13 // 10
    scheduled_date = last_date + timedelta(days=next_interval_value)
    due_days = _days_until(scheduled_date, today)
    next_interval_value = 0 if due_days < 0 else next_interval_value
    return {
        "next_interval": next_interval_value,
        "next_date": _format_date(scheduled_date),
    }


def predict_next_reviews(words, today=None):
    return [
        predict_next_review_word(word, today) for word in words if word.get("id")
    ]


def update_word_after_review(word, interval):
    intervals = list(word.get("intervals", []))
    intervals.append(interval)
    last_date = datetime.now().strftime("%Y-%m-%d")
    word["intervals"] = intervals
    word["last_review_date"] = last_date
    return word


def schedule_new_word(word, first_interval=1, today=None):
    word["intervals"] = [first_interval]
    word["last_review_date"] = _format_date(
        datetime.now() + timedelta(days=first_interval)
    )
    return word


def merge_predictions(predictions, default_interval=0):
    merged = []
    for prediction in predictions:
        merged.append(
            {
                "next_interval": prediction.get("next_interval", default_interval),
                "next_date": prediction.get("next_date"),
            }
        )
    return merged
