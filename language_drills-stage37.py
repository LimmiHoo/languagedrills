# === Stage 37: Экспорт в CSV ===
# Project: LanguageDrills
import csv
import io
from datetime import date


def _quote_field(field):
    if field is None:
        field = ""
    field = str(field)
    if (
        any(ch in field for ch in [',', '"', '\n', '\r'])
        or field.strip() != field
    ):
        return '"' + field.replace('"', '""') + '"'
    return field


def export_drills_to_csv(drills):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, escapechar='\\')
    writer.writerow(["word", "language", "level", "next_review_date"])
    for drill in drills:
        writer.writerow([
            drill["word"],
            drill["language"],
            drill["level"],
            drill["next_review_date"].isoformat() if drill["next_review_date"] else "",
        ])
    return buffer.getvalue()


def drill_to_row(drill):
    return [
        drill["word"],
        drill["language"],
        drill["level"],
        drill["next_review_date"].isoformat() if drill["next_review_date"] else "",
    ]


def parse_csv_line(line, delimiter=",", escapechar="\\"):
    fields = []
    field = ""
    in_quotes = False
    index = 0
    while index < len(line):
        char = line[index]
        if in_quotes:
            if char == escapechar and index + 1 < len(line):
                field += line[index + 1]
                index += 2
                continue
            if char == '"':
                if index + 1 < len(line) and line[index + 1] == '"':
                    field += '"'
                    index += 2
                    continue
                in_quotes = False
            else:
                field += char
        else:
            if char == '"':
                in_quotes = True
            elif char == delimiter:
                fields.append(field)
                field = ""
            else:
                field += char
        index += 1
    fields.append(field)
    return fields


def parse_drills_from_csv(text):
    reader = csv.reader(io.StringIO(text))
    rows = list(reader)
    if not rows:
        return []
    drills = []
    for row in rows[1:]:
        if not row or all(cell.strip() == "" for cell in row):
            continue
        drills.append({
            "word": row[0] if len(row) > 0 else "",
            "language": row[1] if len(row) > 1 else "",
            "level": row[2] if len(row) > 2 else "",
            "next_review_date": None,
        })
        if len(row) > 3 and row[3]:
            try:
                drills[-1]["next_review_date"] = date.fromisoformat(row[3])
            except ValueError:
                drills[-1]["next_review_date"] = None
    return drills
