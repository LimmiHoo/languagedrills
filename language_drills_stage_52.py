# === Stage 52: Интерактивное меню ===
# Project: LanguageDrills
COMMANDS = {
    "add": "add word",
    "show": "show words",
    "list": "list words",
    "quit": "quit",
}


def print_menu():
    print("--- WORD MENU ---")
    for key, label in COMMANDS.items():
        print(f"  {key:<8} {label}")
    print("-----------------")


def add_word(store, word, language, level):
    store.append({"word": word, "language": language,
                  "level": level, "next_review": None})
    print(f"Added word: {word} ({language})")


def show_words(store):
    if not store:
        print("No words stored yet.")
        return
    print("--- STORED WORDS ---")
    for item in store:
        print(item["word"], item["language"], item["level"],
              item["next_review"])
    print("---------------------")


def list_words(store):
    if not store:
        print("No words stored yet.")
        return
    for index, item in enumerate(store, start=1):
        print(f"{index}. {item['word']} [{item['language']}] "
              f"level {item['level']} next {item['next_review']}")


def handle_command(command, store):
    if command in COMMANDS:
        action = COMMANDS[command]
        if action == "add word":
            word = input("Word: ").strip()
            language = input("Language (en/es/ru): ").strip()
            level = input("Level (new/known): ").strip()
            add_word(store, word, language, level)
        elif action == "show words":
            show_words(store)
        elif action == "list words":
            list_words(store)
        elif action == "quit":
            print("Goodbye.")
    else:
        print(f"Unknown command: {command}")
        print_menu()


def main():
    store = []
    print_menu()
    while True:
        command = input("Command> ").strip().lower()
        if command in ("quit", "exit"):
            print("Goodbye.")
            break
        if command == "":
            continue
        handle_command(command, store)


if __name__ == "__main__":
    main()
