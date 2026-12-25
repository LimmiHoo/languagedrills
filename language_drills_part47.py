# === Stage 47: Цветной вывод ===
# Project: LanguageDrills
import os

ANSI_RESET = "\033[0m"
ANSI_BOLD = "\033[1m"
ANSI_DIM = "\033[2m"
ANSI_RED = "\033[31m"
ANSI_GREEN = "\033[32m"
ANSI_YELLOW = "\033[33m"
ANSI_BLUE = "\033[34m"
ANSI_MAGENTA = "\033[35m"
ANSI_CYAN = "\033[36m"
ANSI_WHITE = "\033[37m"
ANSI_BG_RED = "\033[41m"
ANSI_BG_GREEN = "\033[42m"
ANSI_BG_YELLOW = "\033[43m"

COLORS_ENABLED = os.environ.get("NO_COLOR") is None


def color(text, *codes):
    if not COLORS_ENABLED or not codes:
        return text
    return "".join((ANSI_RESET, *codes, text, ANSI_RESET))


def bold(text):
    return color(text, ANSI_BOLD)


def dim(text):
    return color(text, ANSI_DIM)


def red(text):
    return color(text, ANSI_RED)


def green(text):
    return color(text, ANSI_GREEN)


def yellow(text):
    return color(text, ANSI_YELLOW)


def cyan(text):
    return color(text, ANSI_CYAN)


def magenta(text):
    return color(text, ANSI_MAGENTA)


def background_red(text):
    return color(text, ANSI_BG_RED)


def background_yellow(text):
    return color(text, ANSI_BG_YELLOW)


def background_green(text):
    return color(text, ANSI_BG_GREEN)


def render_word(word, language, level):
    level_color = {
        "beginner": ANSI_GREEN,
        "intermediate": ANSI_YELLOW,
        "advanced": ANSI_RED,
    }.get(level, ANSI_WHITE)
    return (
        bold(magenta(word))
        + dim("  ")
        + cyan(language)
        + dim("  ")
        + color(f"[{level}]", level_color)
    )


def render_correct():
    return background_green(bold("Correct"))


def render_wrong():
    return background_red(bold("Wrong"))


def render_hint(hint_text):
    return dim(hint_text)


def render_header(title):
    return bold(cyan(title))


def render_footer(message):
    return dim(message)


def render_progress(current, total):
    return color(f"{current}/{total}", ANSI_DIM)


def render_level_badge(level):
    level_color = {
        "beginner": ANSI_GREEN,
        "intermediate": ANSI_YELLOW,
        "advanced": ANSI_RED,
    }.get(level, ANSI_WHITE)
    return color(f"LEVEL {level.upper()}", level_color, ANSI_BOLD)


def print_screen(title, subtitle):
    print()
    print(render_header(title))
    if subtitle:
        print(render_footer(subtitle))
    print()
