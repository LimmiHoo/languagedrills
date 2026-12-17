# === Stage 29: Календарная сетка ===
# Project: LanguageDrills
from calendar import monthrange


class CalendarGrid:
    def __init__(self, reviews, year, month):
        self.reviews = reviews
        self.year = year
        self.month = month

    def _grid_cells(self):
        days_in_month = monthrange(self.year, self.month)[1]
        first_weekday = monthrange(self.year, self.month)[0]
        cells = [None] * (first_weekday + days_in_month)
        for index, review in enumerate(self.reviews):
            if 0 <= review["day"] <= days_in_month:
                cells[review["day"] - 1] = review["next"]
        return cells

    def render(self):
        days_in_month = monthrange(self.year, self.month)[1]
        weekdays = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
        lines = []
        lines.append("   " + " ".join(weekdays))
        week = []
        for day in range(1, days_in_month + 1):
            review = self._find(day)
            label = str(day)
            if review:
                label += " *" + review["next"]
            week.append(label)
            if len(week) == 7:
                lines.append(" ".join(week))
                week = []
        if week:
            lines.append(" ".join(week))
        return "\n".join(lines)

    def _find(self, day):
        for review in self.reviews:
            if review["day"] == day:
                return review
        return None
