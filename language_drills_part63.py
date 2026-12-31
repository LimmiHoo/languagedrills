# === Stage 63: Проверка целостности ===
# Project: LanguageDrills
import datetime
from collections import defaultdict


def build_index(records):
    """Return a mapping: (language, kind) -> list of record ids."""
    index = defaultdict(list)
    for record in records:
        key = (record.get("language"), record.get("kind"))
        index[key].append(record.get("id"))
    return index


def validate_integrity(records):
    """Find simple data problems in the records collection.

    Checks:
      * duplicate ids
      * missing or empty core fields
      * non-positive level
      * next due date earlier than today
      * orphan revisions (revision id not present in records)

    Returns a list of problem descriptions.
    """
    today = datetime.date.today()
    problems = []

    seen_ids = {}
    for record in records:
        rid = record.get("id")
        if rid in seen_ids:
            problems.append(f"duplicate id: {rid!r}")
        else:
            seen_ids[rid] = True

        language = record.get("language")
        if not language or not str(language).strip():
            problems.append(f"missing language for id {rid!r}")
            continue

        word = record.get("word")
        if word is None or str(word).strip() == "":
            problems.append(f"missing word for id {rid!r}")
            continue

        level = record.get("level")
        if level is None or level <= 0:
            problems.append(f"invalid level for id {rid!r}")
            continue

        due = record.get("next_due")
        if due is not None and due < today:
            problems.append(f"due date in the past for id {rid!r}")

    revisions = record.get("revisions", [])
    for revision in revisions:
        ref = revision.get("ref_id")
        if ref not in seen_ids:
            problems.append(f"orphan revision: {revision.get('id')!r}")

    return problems


def fix_simple_problems(records, problems):
    """Apply safe automatic fixes for detected problems.

    Returns a list describing each fix that was applied.
    """
    applied = []

    fixed_ids = set()
    for problem in problems:
        if not problem.startswith("missing") or "id" not in problem:
            continue
        rid = problem.split("id ")[-1].rstrip("'")
        if rid in fixed_ids:
            continue
        fixed_ids.add(rid)

        original = next((r for r in records if r.get("id") == rid), None)
        if original is None:
            continue

        language = original.get("language")
        if original.get("word") is None and language:
            original["word"] = "unknown"
            applied.append(f"filled missing word for id {rid!r}")

        if original.get("level") is None or original.get("level") <= 0:
            original["level"] = 1
            applied.append(f"reset level for id {rid!r}")

        due = original.get("next_due")
        if due is not None and due < datetime.date.today():
            original["next_due"] = datetime.date.today()
            applied.append(f"reset due date for id {rid!r}")

    return applied
