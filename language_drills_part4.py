# === Stage 4: Редактирование записей ===
# Project: LanguageDrills
def validate_word_update(word_id, changes):
    valid_fields = {"word", "language", "level", "next_review_date"}
    allowed = set(changes.keys())
    invalid = allowed - valid_fields
    if invalid:
        raise ValueError("Cannot update fields: " + ", ".join(sorted(invalid)))
    if "word" in changes and changes["word"] != changes["word"].strip():
        raise ValueError("Word must not contain leading or trailing spaces")
    if "language" in changes:
        if changes["language"] not in ("en", "ru"):
            raise ValueError("Language must be 'en' or 'ru'")
    if "level" in changes:
        level = int(changes["level"])
        if level < 0 or level > 3:
            raise ValueError("Level must be between 0 and 3")
    if "next_review_date" in changes:
        if changes["next_review_date"] is None:
            raise ValueError("next_review_date must be a valid date or None")
    return True


def update_word(word_id, changes):
    words = _load_words()
    target = None
    for word in words:
        if word["id"] == word_id:
            target = word
            break
    if target is None:
        raise KeyError("Word not found: " + str(word_id))
    for key, value in changes.items():
        if key in valid_fields:
            target[key] = value
    _save_words(words)
    return target


def _load_words():
    import json
    import os
    path = os.path.join(os.path.dirname(__file__), "words.json")
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        return []
    return data


def _save_words(words):
    import json
    import os
    path = os.path.join(os.path.dirname(__file__), "words.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=2)
