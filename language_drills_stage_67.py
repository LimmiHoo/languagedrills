# === Stage 67: Генератор демо-данных ===
# Project: LanguageDrills
import random

DEFAULT_SEED = 20240607
WORDS_PER_LANGUAGE = 400
PHRASES_PER_LANGUAGE = 120
LESSONS_PER_LANGUAGE = 30
LANGUAGES = ["Spanish", "French", "German", "Italian", "Portuguese"]
ADJECTIVE_POOL = [
    "big", "small", "happy", "sad", "quick", "slow", "bright", "dark",
    "loud", "quiet", "warm", "cold", "sweet", "sour", "soft", "sharp",
]
NOUN_POOL = [
    "cat", "dog", "house", "tree", "river", "mountain", "ocean", "forest",
    "city", "country", "school", "market", "bridge", "garden", "desert",
]
VERB_POOL = [
    "walk", "run", "read", "write", "speak", "listen", "travel", "build",
    "plant", "paint", "sing", "dance", "cook", "clean", "drive", "swim",
]
COMMON_PHRASES = [
    "Hello", "Goodbye", "Thank you", "Please", "Yes", "No", "Sorry",
    "Excuse me", "How are you", "I am fine", "Nice to meet you",
    "Good morning", "Good night", "See you later", "Good luck",
]


def seed_rng(seed):
    generator = random.Random(seed)
    generator.sample = staticmethod(generator.sample)
    return generator


def generate_words(rng, count):
    items = []
    for _ in range(count):
        word = rng.choice(VERB_POOL)
        adjective = rng.choice(ADJECTIVE_POOL)
        noun = rng.choice(NOUN_POOL)
        items.append({
            "word": f"{adjective} {noun}",
            "translation": f"{adjective} {word}",
            "language": rng.choice(LANGUAGES),
            "level": rng.randint(1, 5),
            "next_review": None,
        })
    return items


def generate_phrases(rng, count):
    items = []
    for _ in range(count):
        phrase = rng.choice(COMMON_PHRASES)
        items.append({
            "phrase": phrase,
            "translation": rng.choice(VERB_POOL),
            "language": rng.choice(LANGUAGES),
            "level": rng.randint(1, 5),
            "next_review": None,
        })
    return items


def generate_lessons(rng, count):
    items = []
    for _ in range(count):
        title = f"Lesson {rng.randint(1, 99)}"
        topic = rng.choice(ADJECTIVE_POOL)
        items.append({
            "title": title,
            "topic": topic,
            "language": rng.choice(LANGUAGES),
            "lesson_type": rng.choice(["vocabulary", "grammar", "listening"]),
            "word_count": rng.randint(10, 50),
            "phrase_count": rng.randint(2, 10),
        })
    return items


def generate_full_dataset(seed=DEFAULT_SEED, verbose=True):
    rng = seed_rng(seed)
    dataset = {
        "languages": list(LANGUAGES),
        "words": {},
        "phrases": {},
        "lessons": {},
        "seed": seed,
    }
    for language in dataset["languages"]:
        dataset["words"][language] = generate_words(rng, WORDS_PER_LANGUAGE)
        dataset["phrases"][language] = generate_phrases(rng, PHRASES_PER_LANGUAGE)
        dataset["lessons"][language] = generate_lessons(rng, LESSONS_PER_LANGUAGE)
    if verbose:
        print(f"Generated demo dataset with seed={seed}")
        for language in dataset["languages"]:
            print(f"  {language}: "
                  f"{len(dataset['words'][language])} words, "
                  f"{len(dataset['phrases'][language])} phrases, "
                  f"{len(dataset['lessons'][language])} lessons")
    return dataset
