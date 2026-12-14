# === Stage 26: Интервальные повторения ===
# Project: LanguageDrills
import datetime

DEFAULT_INTERVALS = {
    0: datetime.timedelta(days=1),
    1: datetime.timedelta(days=3),
    2: datetime.timedelta(days=7),
    3: datetime.timedelta(days=14),
    4: datetime.timedelta(days=30),
    5: datetime.timedelta(days=60),
    6: datetime.timedelta(days=90),
}


class ReviewItem:
    def __init__(self, text, language, level, due_date):
        self.text = text
        self.language = language
        self.level = level
        self.next_review = due_date

    def is_due(self, today=None):
        today = today or datetime.date.today()
        return self.next_review <= today


class SpacedRepetitionScheduler:

    @staticmethod
    def interval_for_level(level):
        level = max(0, level)
        return DEFAULT_INTERVALS.get(level, DEFAULT_INTERVALS[6])

    def schedule_next(self, review_item, today=None):
        today = today or datetime.date.today()
        interval = self.interval_for_level(review_item.level)
        return datetime.date.fromordinal(today.toordinal() + interval.toordinal())

    def due_items(self, reviews, today=None):
        today = today or datetime.date.today()
        return [r for r in reviews if r.is_due(today)]

    def advance_due_items(self, reviews, today=None, correct=True):
        today = today or datetime.date.today()
        updated = []
        for review in self.due_items(reviews, today):
            if correct:
                review.level = min(review.level + 1, 6)
            else:
                review.level = max(0, review.level - 1)
            review.next_review = self.schedule_next(review, today)
            updated.append(review)
        return updated

    def reset(self, review_item):
        return datetime.date.today()
