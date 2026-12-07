# === Stage 9: Текстовый поиск ===
# Project: LanguageDrills
import re


def highlight_matches(text, term):
    if not text or not term:
        return text
    pattern = re.compile(re.escape(term), re.IGNORECASE)
    return pattern.sub(lambda m: f"<mark>{m.group(0)}</mark>", text)


def search_words(words, term, limit=20):
    if not term:
        return []
    lowered = term.lower()
    results = []
    for word in words:
        if lowered in word.get("word", ""):
            results.append(word)
            if len(results) >= limit:
                break
    return results


def format_result(row, term):
    return highlight_matches(row, term)


if __name__ == "__main__":
    sample = [
        {"word": "Apple", "language": "en", "level": 3, "next_review": "2025-01-10"},
        {"word": "banana", "language": "en", "level": 1, "next_review": "2025-01-11"},
        {"word": "GRAPE", "language": "en", "level": 2, "next_review": "2025-01-12"},
    ]
    query = "app"
    for row in search_words(sample, query):
        print(format_result(row["word"], query))
