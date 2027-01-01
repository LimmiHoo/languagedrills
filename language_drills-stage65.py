# === Stage 65: Кэш отчётов ===
# Project: LanguageDrills
import hashlib
import json
import os
import time


def cache_key(*parts):
    raw = "|".join(str(p) for p in parts)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


class ReportCache:
    def __init__(self, directory):
        self.directory = directory
        self._memory = {}

    def _path(self, key):
        return os.path.join(self.directory, key + ".json")

    def get(self, key, generator):
        if key in self._memory:
            entry = self._memory[key]
            if time.time() - entry["time"] < entry["ttl"]:
                return entry["value"]
        for path in (self._path(key),):
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as handle:
                    payload = json.load(handle)
                if time.time() - payload["time"] < payload["ttl"]:
                    self._memory[key] = payload
                    return payload["value"]
        value = generator()
        self.set(key, value)
        return value

    def set(self, key, value, ttl=300):
        payload = {"time": time.time(), "ttl": ttl, "value": value}
        self._memory[key] = payload
        path = self._path(key)
        try:
            with open(path, "w", encoding="utf-8") as handle:
                json.dump(payload, handle)
        except OSError:
            self._memory.pop(key, None)

    def invalidation(self, key):
        self._memory.pop(key, None)
        path = self._path(key)
        if os.path.exists(path):
            os.remove(path)

    def clear(self):
        self._memory.clear()
        for name in os.listdir(self.directory):
            if name.endswith(".json"):
                os.remove(os.path.join(self.directory, name))
