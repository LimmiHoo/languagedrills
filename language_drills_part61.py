# === Stage 61: Тесты импорта и экспорта ===
# Project: LanguageDrills
import csv
import json
from io import StringIO

from language_drills.models import Word, Review
from language_drills.serializers import to_dict, from_dict


def export_to_json(records, io_string):
    data = [to_dict(record) for record in records]
    json.dump(data, io_string, ensure_ascii=False, indent=2)
    return io_string.getvalue()


def import_from_json(io_string):
    io_string.seek(0)
    data = json.load(io_string)
    return [from_dict(item) for item in data]


def export_to_csv(records, io_string):
    writer = csv.writer(io_string)
    writer.writerow(["id", "word", "language", "level", "next_review_date", "correct", "incorrect"])
    for record in records:
        writer.writerow([record.id, record.word, record.language, record.level,
                         record.next_review_date, record.correct, record.incorrect])
    return io_string.getvalue()


def import_from_csv(io_string):
    io_string.seek(0)
    reader = csv.DictReader(io_string)
    records = []
    for row in reader:
        records.append(Word(
            id=int(row["id"]),
            word=row["word"],
            language=row["language"],
            level=row["level"],
            next_review_date=row["next_review_date"],
        ))
    return records


def roundtrip_json(records, io_string):
    export_to_json(records, io_string)
    io_string.seek(0)
    return import_from_json(io_string)


def roundtrip_csv(records, io_string):
    export_to_csv(records, io_string)
    io_string.seek(0)
    return import_from_csv(io_string)
