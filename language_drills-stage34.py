# === Stage 34: Рекомендации ===
# Project: LanguageDrills
from datetime import date, timedelta


def recommend_next_action(user, due_count, queue_count, streak):
    """Return a suggestion describing what the user should focus on next.

    user:   dict with keys 'streak', 'level', 'last_review_date'.
    due_count: number of due reviews.
    queue_count: number of new items waiting to be learned.
    streak: current learning streak in days.
    """
    if user and user.get("last_review_date"):
        last = user["last_review_date"]
        days_since = (date.today() - last).days
        if days_since == 0:
            review_today = True
        elif days_since <= 2:
            review_today = False
        else:
            review_today = True
    else:
        review_today = False

    if review_today and due_count > queue_count:
        return ("review", "Review your due cards first: %d due." % due_count)
    if review_today and due_count <= queue_count:
        return ("review", "You have %d due, review them then study the queue." % due_count)
    if not review_today and queue_count > 0:
        return ("study", "Study new cards: %d available." % queue_count)
    if not review_today and queue_count == 0:
        return ("rest", "You are caught up. Take a break and review tomorrow.")

    if streak >= 7:
        return ("challenge", "Great streak of %d days! Try a timed challenge." % streak)
    if streak >= 3:
        return ("maintain", "Keep your %d-day streak going." % streak)
    if streak == 0:
        return ("start", "Start today to build your first streak.")

    return ("review", "Pick any card and keep the momentum going.")
