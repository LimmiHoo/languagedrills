# === Stage 23: Аномальные значения ===
# Project: LanguageDrills
import statistics


def detect_anomalies(word_values, threshold_std=2.0):
    """
    Detect anomalous 'word' field values using a simple statistical method.
    Treats the numeric 'word' values as a sample and flags values whose
    distance from the mean exceeds a configurable number of standard
    deviations (default 2.0).
    """
    if not word_values:
        return []
    if len(word_values) < 2:
        return []

    mean = statistics.fmean(word_values)
    stdev = statistics.pstdev(word_values)

    if stdev == 0:
        return []

    lower_bound = mean - threshold_std * stdev
    upper_bound = mean + threshold_std * stdev

    anomalies = []
    for idx, value in enumerate(word_values):
        if value < lower_bound or value > upper_bound:
            anomalies.append({"index": idx, "value": value})

    return anomalies
