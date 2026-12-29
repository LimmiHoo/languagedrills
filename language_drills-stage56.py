# === Stage 56: Алиасы команд ===
# Project: LanguageDrills
import datetime

ALIASES = {
    "add": "add_word",
    "phrase": "add_phrase",
    "lesson": "add_lesson",
    "rev": "review",
    "today": "today",
    "help": "help",
    "quit": "quit",
}

KEYWORDS = {
    "word": "word",
    "phrase": "phrase",
    "lesson": "lesson",
    "word:": "word",
    "phrase:": "phrase",
    "lesson:": "lesson",
}

USER_SHORTCUTS = {}
SHORTCUTS_FILE = "drill_shortcuts.txt"


def load_shortcuts(path=SHORTCUTS_FILE):
    shortcuts = {}
    try:
        with open(path, "r", encoding="utf-8") as handle:
            for raw_line in handle:
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue
                if ":" not in line:
                    continue
                key, value = line.split(":", 1)
                key = key.strip().lower()
                value = value.strip()
                if key and value:
                    shortcuts[key] = value
    except FileNotFoundError:
        pass
    return shortcuts


def save_shortcuts(shortcuts, path=SHORTCUTS_FILE):
    with open(path, "w", encoding="utf-8") as handle:
        for shortcut_key in sorted(shortcuts, key=str.lower):
            handle.write("{}: {}\n".format(shortcut_key, shortcuts[shortcut_key]))


def resolve_alias(token):
    token = token.strip().lower()
    if not token:
        return None
    if token in ALIASES:
        return ALIASES[token]
    if token in KEYWORDS:
        return KEYWORDS[token]
    for shortcut_key, shortcut_value in USER_SHORTCUTS.items():
        if token == shortcut_key:
            return shortcut_value
        if token.startswith(shortcut_key):
            return shortcut_value
    return token


def register_shortcut(shortcut_key, shortcut_value):
    USER_SHORTCUTS[shortcut_key.strip().lower()] = shortcut_value.strip()
    save_shortcuts(USER_SHORTCUTS)


def remove_shortcut(shortcut_key):
    if shortcut_key in USER_SHORTCUTS:
        del USER_SHORTCUTS[shortcut_key.strip().lower()]
        save_shortcuts(USER_SHORTCUTS)
        return True
    return False


def list_shortcuts():
    if not USER_SHORTCUTS:
        return []
    return sorted(USER_SHORTCUTS.items(), key=lambda item: str.lower(item[0]))


def get_shortcut_value(shortcut_key):
    return USER_SHORTCUTS.get(shortcut_key.strip().lower())


def clear_shortcuts():
    USER_SHORTCUTS.clear()
    save_shortcuts(USER_SHORTCUTS)
