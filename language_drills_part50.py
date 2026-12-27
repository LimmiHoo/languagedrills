# === Stage 50: Настройки из окружения ===
# Project: LanguageDrills
import os
from datetime import datetime, timedelta


PROJECT_PREFIX = "LANGUAGEDRILLS"


def load_project_settings():
    settings = {}
    env = os.environ
    keys = [
        "PREFIX",
        "DAILY_QUOTA",
        "MAX_CONSECUTIVE",
        "SESSION_MINUTES",
        "INTERVAL_MULTIPLIER",
        "DEFAULT_LANGUAGE",
        "DEFAULT_LEVEL",
        "REMEMBER_DAYS",
        "TIMEZONE_OFFSET",
    ]
    for key in keys:
        env_key = f"{PROJECT_PREFIX}_{key}"
        raw = env.get(env_key)
        if raw is None or raw == "":
            continue
        settings[key] = _coerce(key, raw)
    return settings


def _coerce(key, raw):
    try:
        if key == "DEFAULT_LANGUAGE":
            return raw.strip()
        return int(raw)
    except (TypeError, ValueError):
        return raw


def get_next_review_date(days_from_now):
    today = datetime.now()
    return today + timedelta(days=days_from_now)


def parse_int_or_default(name, raw, default):
    try:
        return int(raw)
    except (TypeError, ValueError):
        return default


def build_review_schedule(count, interval_days):
    schedule = []
    for i in range(count):
        offset = interval_days * (i + 1)
        schedule.append(get_next_review_date(offset))
    return schedule


if __name__ == "__main__":
    settings = load_project_settings()
    for key, value in settings.items():
        print(f"{key}={value}")
