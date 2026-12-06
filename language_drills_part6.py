# === Stage 6: Связи между сущностями ===
# Project: LanguageDrills
import datetime


def fetch_due_reviews_for_word(word_id, reviews_by_word, now=None):
    """Return all reviews for the given word that are due for repetition.

    A review is due when its next review date is at or before the current
    timestamp. The reviews are returned sorted by their next review date so
    that the most overdue ones come first.
    """
    if now is None:
        now = datetime.datetime.now()
    return _select_due_reviews(word_id, reviews_by_word, now)


def _select_due_reviews(word_id, reviews_by_word, now):
    """Filter reviews for the word that are due and order them by urgency."""
    if word_id not in reviews_by_word:
        return []
    eligible = [
        review
        for review in reviews_by_word[word_id]
        if review["next_review_date"] <= now
    ]
    return sorted(
        eligible,
        key=lambda review: review["next_review_date"],
    )


def verify_word_review_integrity(word_id, reviews_by_word):
    """Check the integrity of the reviews-to-word association.

    Verifies that every review of the word points back to the same word id,
    that no review is missing a next review date, and that the word actually
    has at least one review. Returns a tuple of (is_valid, errors) where errors
    is a list of human readable messages describing every problem found.
    """
    errors = []

    if word_id not in reviews_by_word:
        return False, ["Word has no associated reviews."]

    reviews = reviews_by_word[word_id]
    if not reviews:
        return False, ["Word has no associated reviews."]

    for index, review in enumerate(reviews):
        if review.get("word_id") != word_id:
            errors.append(
                "Review #{0} of word references a different word_id.".format(index)
            )
        if "next_review_date" not in review or review["next_review_date"] is None:
            errors.append(
                "Review #{0} of word is missing a next_review_date.".format(index)
            )

    return (len(errors) == 0), errors


def build_reviews_by_word(reviews):
    """Group a flat list of reviews into a mapping of word_id to reviews."""
    reviews_by_word = {}
    for review in reviews:
        word_id = review.get("word_id")
        if word_id is None:
            continue
        reviews_by_word.setdefault(word_id, []).append(review)
    return reviews_by_word
