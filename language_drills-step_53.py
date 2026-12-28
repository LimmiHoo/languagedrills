# === Stage 53: Подкоманды argparse ===
# Project: LanguageDrills
import argparse
import json
from datetime import date


def _load_words(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _save_words(path, words):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(words, handle, ensure_ascii=False, indent=2)


def _word_to_record(word):
    return {
        "word": word["word"],
        "language": word["language"],
        "level": word["level"],
        "next_review": word["next_review"],
    }


def _find_word_index(words, target):
    for index, entry in enumerate(words):
        if entry["word"] == target:
            return index
    return -1


def _add_word(words, new_word):
    new_word = _word_to_record(new_word)
    if _find_word_index(words, new_word["word"]) != -1:
        print(f"Word already exists: {new_word['word']}")
        return
    words.append(new_word)
    print(f"Added: {new_word['word']}")


def _list_words(words):
    if not words:
        print("No words.")
        return
    for entry in words:
        print(f"{entry['word']} ({entry['language']}, L{entry['level']}, {entry['next_review']})")


def _show_word(words, target):
    index = _find_word_index(words, target)
    if index == -1:
        print(f"Word not found: {target}")
        return
    entry = words[index]
    print(f"Word: {entry['word']}")
    print(f"Language: {entry['language']}")
    print(f"Level: {entry['level']}")
    print(f"Next review: {entry['next_review']}")


def build_parser():
    parser = argparse.ArgumentParser(prog="language_drills", description="LanguageDrills")
    subcommands = parser.add_subparsers(dest="command")

    word_parser = subcommands.add_parser("word", help="Word commands")
    word_subcommands = word_parser.add_subparsers(dest="word_command")

    add_parser = word_subcommands.add_parser("add", help="Add a word")
    add_parser.add_argument("word", help="The word text")
    add_parser.add_argument("--language", default="en", help="Language code")
    add_parser.add_argument("--level", default=1, type=int, help="Learning level")
    add_parser.add_argument("--next-review", default=date.today().isoformat(), help="Next review date")

    list_parser = word_subcommands.add_parser("list", help="List all words")

    show_parser = word_subcommands.add_parser("show", help="Show one word")
    show_parser.add_argument("word", help="The word text")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "word":
        words = _load_words("words.json")
        if args.word_command == "add":
            _add_word(words, args)
            _save_words("words.json", words)
        elif args.word_command == "list":
            _list_words(words)
        elif args.word_command == "show":
            _show_word(words, args.word)
        else:
            parser.print_help()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
