# === Stage 36: Импорт из JSON ===
# Project: LanguageDrills
import json
from datetime import datetime, timedelta

class Record:
    def __init__(self, word, language, level, next_review):
        self.word = word
        self.language = language
        self.level = level
        self.next_review = next_review

class ImportReport:
    def __init__(self):
        self.accepted = []
        self.rejected = []

    def to_dict(self):
        return {
            "accepted": [r.to_dict() for r in self.accepted],
            "rejected": [r.to_dict() for r in self.rejected],
        }

    def summary(self):
        return {
            "accepted": len(self.accepted),
            "rejected": len(self.rejected),
            "total": len(self.accepted) + len(self.rejected),
        }

REQUIRED_FIELDS = {"word", "language", "level", "next_review"}
VALID_LEVELS = {"new", "learning", "review", "mature"}

def parse_next_review(value):
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%S.%f"):
            try:
                return datetime.strptime(value, fmt).date()
            except ValueError:
                continue
    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(value).date()
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value).date()
        except ValueError:
            pass
    return None

def validate_record(data):
    if not isinstance(data, dict):
        return False, "record must be an object"
    if not REQUIRED_FIELDS.issubset(data.keys()):
        return False, "missing required fields"
    word = data["word"]
    if not isinstance(word, str) or not word.strip():
        return False, "word must be a non-empty string"
    language = data["language"]
    if not isinstance(language, str) or not language.strip():
        return False, "language must be a non-empty string"
    level = data["level"]
    if level not in VALID_LEVELS:
        return False, "level must be one of " + ", ".join(sorted(VALID_LEVELS))
    next_review = parse_next_review(data.get("next_review"))
    if next_review is None:
        return False, "next_review must be a valid date"
    return True, None

def import_from_json(json_string):
    report = ImportReport()
    try:
        payload = json.loads(json_string)
    except json.JSONDecodeError as exc:
        report.rejected.append({"raw": json_string, "error": "invalid json", "detail": str(exc)})
        return report

    if isinstance(payload, dict):
        records = payload.get("records")
        if records is None:
            records = payload.get("items")
        if records is None:
            records = [payload]
        if not isinstance(records, list):
            report.rejected.append({"raw": json_string, "error": "expected a list of records"})
            return report
    elif isinstance(payload, list):
        records = payload
    else:
        report.rejected.append({"raw": json_string, "error": "expected object or array"})
        return report

    for index, item in enumerate(records):
        raw = json.dumps(item, ensure_ascii=False)
        ok, reason = validate_record(item)
        if not ok:
            report.rejected.append({"index": index, "raw": raw, "error": reason})
            continue
        report.accepted.append(Record(
            word=item["word"].strip(),
            language=item["language"].strip(),
            level=item["level"],
            next_review=next_review,
        ))

    return report
