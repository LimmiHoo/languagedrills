# === Stage 45: Табличный вывод ===
# Project: LanguageDrills
def truncate(value, limit):
    if value is None:
        return ""
    text = str(value)
    if len(text) <= limit:
        return text
    if limit <= 1:
        return text[:limit]
    if limit <= 3:
        return text[:limit - 1] + "…"
    return text[:limit - 1] + "…"


def column_widths(pairs, widths):
    result = dict(widths)
    for key, values in pairs.items():
        for value in values:
            rendered = truncate(value, result[key])
            current = result[key]
            if len(rendered) > current:
                result[key] = len(rendered)
    return result


def render_table(pairs, widths, header=None):
    if header is None:
        header = list(pairs.keys())
    lines = []
    for key in header:
        lines.append("  " + key.ljust(widths[key]))
    for row in pairs.values():
        cells = [truncate(row.get(key, ""), widths[key]) for key in header]
        lines.append("  " + "  ".join(cells))
    return "\n".join(lines)


def print_table(pairs, widths, header=None):
    print(render_table(pairs, widths, header))


if __name__ == "__main__":
    data = [
        ("apple", "en", 3, "2026-01-15"),
        ("guten tag", "de", 1, "2026-01-18"),
        ("bonjour le monde", "fr", 5, "2026-02-03"),
        ("привет, это длинное слово которое нужно будет усечь при выводе", "ru", 2, "2026-03-10"),
    ]
    headers = ["word", "lang", "level", "next"]
    widths = {"word": 20, "lang": 6, "level": 6, "next": 12}
    print_table(
        {
            "word": [row[0] for row in data],
            "lang": [row[1] for row in data],
            "level": [row[2] for row in data],
            "next": [row[3] for row in data],
        },
        widths,
        headers,
    )
