# === Stage 22: Скользящее среднее ===
# Project: LanguageDrills
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if not values:
        return []
    result = []
    window = deque(values[:window])
    for value in values:
        window.append(value)
        if len(window) > window:
            window.popleft()
        result.append(sum(window) / len(window))
    return result


def trailing_moving_average(values, window):
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if not values:
        return []
    result = []
    window = deque(values, maxlen=window)
    for _ in range(len(values)):
        result.append(sum(window) / len(window))
    return result


def moving_average_by_word(records, word_id, window):
    values = [record["score"] for record in records if record["word_id"] == word_id]
    return moving_average(values, window)
