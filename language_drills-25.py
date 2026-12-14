# === Stage 25: Текстовая гистограмма ===
# Project: LanguageDrills
LEVEL_MIN = 1
LEVEL_MAX = 10


def render_level_histogram(values, width=60, symbol="█", empty="·"):
    counts = [0] * (LEVEL_MAX - LEVEL_MIN + 1)
    for level in values:
        index = max(LEVEL_MIN, min(LEVEL_MAX, level))
        counts[index - LEVEL_MIN] += 1
    max_count = max((c for c in counts), default=0)
    if max_count == 0:
        return "No data"
    lines = []
    for index in range(len(counts)):
        level = LEVEL_MIN + index
        length = int(round(width * counts[index] / max_count))
        lines.append(f"  {level:>2}: {symbol * length} {empty * (width - length)} ({counts[index]})")
    return "\n".join(lines)


def render_level_histogram_compact(values, width=60):
    counts = [0] * (LEVEL_MAX - LEVEL_MIN + 1)
    for level in values:
        index = max(LEVEL_MIN, min(LEVEL_MAX, level))
        counts[index - LEVEL_MIN] += 1
    max_count = max((c for c in counts), default=0)
    if max_count == 0:
        return "No data"
    blocks = [""] * width
    for index in range(len(counts)):
        level = LEVEL_MIN + index
        length = int(round(width * counts[index] / max_count))
        for position in range(length):
            blocks[width - length + position] = str(level)
    return "".join(blocks)
