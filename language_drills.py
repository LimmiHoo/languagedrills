# === Stage 1: Каркас модуля ===
# Project: LanguageDrills
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class Word:
    word: str
    language: str
    level: int = 0
    next_review: date = field(default_factory=date.today)


def create_demo_words() -> list[Word]:
    return [
        Word(word="hello", language="en", level=1),
        Word(word="bonjour", language="fr", level=1),
        Word(word="hola", language="es", level=2),
        Word(word="привет", language="ru", level=3),
        Word(word="goodbye", language="en", level=0),
    ]


def main() -> None:
    words = create_demo_words()
    print("LanguageDrills")
    print(f"Demo words: {len(words)}")
    for word in words:
        print(f"{word.word} ({word.language}, level {word.level}, next {word.next_review})")


if __name__ == "__main__":
    main()
