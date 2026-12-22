# === Stage 38: Импорт из CSV ===
# Project: LanguageDrills
from datetime import date


def parse_csv_line(raw_line):
    """Split one CSV line into a list of trimmed, non-empty cells.

    Empty rows (blank or whitespace-only) are skipped by returning None.
    """
    if raw_line is None:
        return None
    stripped = raw_line.strip()
    if not stripped:
        return None
    cells = [field.strip() for field in stripped.split(",")]
    cells = [cell for cell in cells if cell]
    return cells


def parse_word_rows(csv_text):
    """Parse a CSV block of word records.

    Each record is a comma-separated line with fields, in order:
        word, language, level, next_review_date

    Empty lines are skipped. Lines with fewer than four fields are ignored.
    Returns a list of dicts with keys: word, language, level, next_review_date.
    """
    records = []
    for raw_line in csv_text.splitlines():
        cells = parse_csv_line(raw_line)
        if not cells:
            continue
        if len(cells) < 4:
            continue
        records.append({
            "word": cells[0],
            "language": cells[1],
            "level": cells[2],
            "next_review_date": cells[3],
        })
    return records


def parse_phrase_rows(csv_text, header=None):
    """Parse a CSV block of phrase records using a header row.

    The header maps column names to their index in each data row.
    If header is None, columns are read from the first non-empty line.

    Each record is a dict with keys: phrase, language, level, next_review_date.
    Empty lines are skipped.
    """
    records = []
    lines = [line for line in csv_text.splitlines()]
    index = 0

    if header is None:
        header = parse_csv_line(lines[index])
        index += 1

    column_map = {name.lower(): i for i, name in enumerate(header)}
    required = ["phrase", "language", "level", "next_review_date"]
    for name in required:
        if name not in column_map:
            raise ValueError("Missing required column: " + name)

    for raw_line in lines[index:]:
        cells = parse_csv_line(raw_line)
        if not cells:
            continue
        record = {}
        for name in required:
            record[name] = cells[column_map[name]]
        records.append(record)
    return records


def header_from_rows(rows):
    """Build a header list (lowercased names) from the first row of records."""
    if not rows:
        return []
    first = rows[0]
    return [str(key).lower() for key in first]
