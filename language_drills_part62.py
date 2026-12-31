# === Stage 62: Проверки на случайных данных ===
# Project: LanguageDrills
import random


def build_sample_vocabulary(seed=42):
    random.seed(seed)
    words = []
    languages = ["en", "ru", "fr"]
    levels = [1, 2, 3]
    for i in range(20):
        word = f"drill_word_{i}"
        language = languages[i % len(languages)]
        level = levels[i % len(levels)]
        next_date = (random.randint(1, 28) + 1).toordinal()
        words.append({
            "id": i,
            "word": word,
            "language": language,
            "level": level,
            "next_review": next_date,
        })
    return words


def build_sample_reviews(seed=100):
    random.seed(seed)
    reviews = []
    for i in range(15):
        reviews.append({
            "id": i,
            "word_id": random.randint(0, 19),
            "correct": random.choice([True, False]),
            "interval": random.choice([1, 1, 3, 7, 14]),
        })
    return reviews


def validate_vocabulary(words):
    errors = []
    for item in words:
        if "word" not in item or "language" not in item:
            errors.append(f"word #{item.get('id')} missing required fields")
        if item.get("level") not in [1, 2, 3]:
            errors.append(f"word #{item.get('id')} has invalid level")
        if item.get("language") not in ["en", "ru", "fr"]:
            errors.append(f"word #{item.get('id')} has invalid language")
        if not isinstance(item.get("next_review"), int):
            errors.append(f"word #{item.get('id')} has invalid next_review")
    return errors


def validate_reviews(reviews):
    errors = []
    for review in reviews:
        if "word_id" not in review:
            errors.append(f"review #{review.get('id')} missing word_id")
        if not isinstance(review.get("correct"), bool):
            errors.append(f"review #{review.get('id')} has invalid correct flag")
        if review.get("interval") not in [1, 3, 7, 14]:
            errors.append(f"review #{review.get('id')} has invalid interval")
    return errors


def run_property_checks():
    words = build_sample_vocabulary(seed=42)
    reviews = build_sample_reviews(seed=100)
    word_errors = validate_vocabulary(words)
    review_errors = validate_reviews(reviews)
    print(f"Vocabulary items: {len(words)}")
    print(f"Reviews: {len(reviews)}")
    print(f"Vocabulary errors: {len(word_errors)}")
    print(f"Review errors: {len(review_errors)}")
    return word_errors, review_errors


if __name__ == "__main__":
    run_property_checks()
