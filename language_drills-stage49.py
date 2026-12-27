# === Stage 49: Настройки приложения ===
# Project: LanguageDrills
DEFAULT_SETTINGS = {
    "theme": "light",
    "daily_goal": 30,
    "show_hints": True,
    "sound_enabled": True,
    "language": "en",
}

VALID_THEMES = ("light", "dark", "system")
VALID_LANGUAGES = ("en", "es", "fr", "de", "ru")
VALID_HINT_MODES = ("always", "sometimes", "never")


def normalize_theme(value):
    if value not in VALID_THEMES:
        return DEFAULT_SETTINGS["theme"]
    return value


def normalize_language(value):
    if value not in VALID_LANGUAGES:
        return DEFAULT_SETTINGS["language"]
    return value


def normalize_hint_mode(value):
    if value not in VALID_HINT_MODES:
        return DEFAULT_SETTINGS["show_hints"] and "always" or "never"
    return value


def validate_settings(settings):
    result = dict(DEFAULT_SETTINGS)
    result.update(settings)
    result["theme"] = normalize_theme(result.get("theme"))
    result["language"] = normalize_language(result.get("language"))
    result["show_hints"] = normalize_hint_mode(result.get("show_hints"))
    if not isinstance(result.get("daily_goal"), int) or result["daily_goal"] <= 0:
        result["daily_goal"] = DEFAULT_SETTINGS["daily_goal"]
    if not isinstance(result.get("sound_enabled"), bool):
        result["sound_enabled"] = DEFAULT_SETTINGS["sound_enabled"]
    return result


def load_settings(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = _read_settings(handle)
    except (OSError, ValueError):
        return validate_settings({})
    return validate_settings(raw)


def save_settings(settings, path):
    with open(path, "w", encoding="utf-8") as handle:
        _write_settings(handle, settings)


def _read_settings(handle):
    raw = {}
    for line in handle:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        raw[key] = value
    return raw


def _write_settings(handle, settings):
    handle.write("# LanguageDrills settings\n")
    handle.write("# Format: key=value\n")
    for key in DEFAULT_SETTINGS:
        handle.write("{}={}\n".format(key, settings.get(key)))
