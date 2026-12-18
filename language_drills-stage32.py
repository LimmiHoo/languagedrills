# === Stage 32: Активность по дням недели ===
# Project: LanguageDrills
from collections import Counter


def activity_map_by_weekday(records):
    """Return a text map of activity counts per weekday.

    records is a list of dicts with at least a 'day' key holding one of
    the seven weekday names (Monday..Sunday). The result is a single
    multi-line string showing each weekday and its number of drills.
    """
    counts = Counter()
    for record in records:
        day = record.get("day")
        if day is not None:
            counts[day] += 1

    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday",
                "Friday", "Saturday", "Sunday"]
    lines = []
    for weekday in weekdays:
        total = counts.get(weekday, 0)
        bar = "#" * total
        lines.append("%-10s %3d  %s" % (weekday, total, bar))
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"day": "Monday"}, {"day": "Monday"}, {"day": "Tuesday"},
        {"day": "Wednesday"}, {"day": "Tuesday"}, {"day": "Tuesday"},
        {"day": "Thursday"}, {"day": "Friday"}, {"day": "Friday"},
        {"day": "Saturday"}, {"day": "Sunday"}, {"day": "Monday"},
    ]
    print(activity_map_by_weekday(sample))
