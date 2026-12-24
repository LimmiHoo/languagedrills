# === Stage 42: Восстановление из копии ===
# Project: LanguageDrills
import os
import json
import datetime


class BackupManager:
    def __init__(self, backup_dir):
        self.backup_dir = backup_dir

    def _validate_word(self, item):
        if not isinstance(item, dict):
            return False
        required = {"word", "language", "level", "next_review"}
        if not required.issubset(item.keys()):
            return False
        if not isinstance(item["word"], str) or item["word"] == "":
            return False
        if not isinstance(item["language"], str) or item["language"] == "":
            return False
        if not isinstance(item["level"], int) or item["level"] < 0:
            return False
        if not isinstance(item["next_review"], datetime.datetime):
            return False
        return True

    def _validate_review(self, item):
        if not isinstance(item, dict):
            return False
        required = {"word", "text", "created"}
        if not required.issubset(item.keys()):
            return False
        if not isinstance(item["word"], str) or item["word"] == "":
            return False
        if not isinstance(item["text"], str) or item["text"] == "":
            return False
        if not isinstance(item["created"], datetime.datetime):
            return False
        return True

    def load_backup(self, filename):
        path = os.path.join(self.backup_dir, filename)
        if not os.path.isfile(path):
            raise FileNotFoundError("Backup file not found: " + path)
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("Invalid backup structure: expected a dictionary")
        if "words" not in data or "reviews" not in data:
            raise ValueError("Invalid backup structure: missing 'words' or 'reviews'")
        words = data["words"]
        reviews = data["reviews"]
        if not isinstance(words, list) or not isinstance(reviews, list):
            raise ValueError("Invalid backup structure: 'words' and 'reviews' must be lists")
        for index, item in enumerate(words):
            if not self._validate_word(item):
                raise ValueError("Invalid word at index " + str(index))
        for index, item in enumerate(reviews):
            if not self._validate_review(item):
                raise ValueError("Invalid review at index " + str(index))
        return data["words"], data["reviews"]

    def export_backup(self, filename, words, reviews):
        os.makedirs(self.backup_dir, exist_ok=True)
        payload = {"words": words, "reviews": reviews}
        with open(os.path.join(self.backup_dir, filename), "w", encoding="utf-8") as file:
            json.dump(payload, file, ensure_ascii=False, indent=2)
