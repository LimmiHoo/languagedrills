# === Stage 10: Поиск по нескольким словам ===
# Project: LanguageDrills
import re


def parse_exclusions(query):
    """Split a search query into a list of positive words and a set of excluded words.

    Words prefixed with '-' are treated as exclusions; everything else is a search term.
    Returns a tuple (positive_terms, excluded_terms).
    """
    terms = []
    for token in query.split():
        if token.startswith("-"):
            excluded = token[1:].strip()
            if excluded:
                terms.append(("exclude", excluded))
        else:
            terms.append(("include", token))
    positive = [t[1] for t in terms if t[0] == "include"]
    excluded = {t[1] for t in terms if t[0] == "exclude"}
    return positive, excluded


def words_match(word, language, positive, excluded):
    """Return True if a word matches all positive terms and none of the excluded ones.

    A word matches a positive term if it contains the term as a case-insensitive substring.
    A word is rejected if it contains any excluded term as a case-insensitive substring.
    """
    lowered = word.lower()
    for term in positive:
        if term.lower() not in lowered:
            return False
    for term in excluded:
        if term.lower() in lowered:
            return False
    return True


def search_words(words, query=None):
    """Search a collection of word records by one or more terms with optional exclusions.

    words is any iterable of objects exposing a 'word' and 'language' attribute.
    query is a string like "cat dog -cat" where '-' introduces exclusions.
    When query is None every record is returned.
    """
    if query is None:
        return list(words)

    positive, excluded = parse_exclusions(query)
    if not positive and not excluded:
        return list(words)

    results = []
    for item in words:
        if words_match(item.word, item.language, positive, excluded):
            results.append(item)
    return results


def search_words_by_language(words, language, query=None):
    """Search only records of a specific language using the same query rules."""
    if query is None:
        return [item for item in words if getattr(item, "language", None) == language]

    positive, excluded = parse_exclusions(query)
    if not positive and not excluded:
        return [item for item in words if getattr(item, "language", None) == language]

    results = []
    for item in words:
        if getattr(item, "language", None) != language:
            continue
        if words_match(item.word, item.language, positive, excluded):
            results.append(item)
    return results


if __name__ == "__main__":
    class Word:
        def __init__(self, word, language, level, next_review):
            self.word = word
            self.language = language
            self.level = level
            self.next_review = next_review

    sample = [
        Word("cat", "en", 2, 20250110),
        Word("dog", "en", 1, 20250111),
        Word("gato", "es", 3, 20250112),
        Word("perro", "es", 2, 20250113),
        Word("chat", "fr", 1, 20250114),
    ]

    print(search_words(sample, "cat dog"))
    print(search_words(sample, "cat -cat"))
    print(search_words(sample, "cat -dog"))
    print(search_words_by_language(sample, "es", "perro"))
    print(search_words(sample))
