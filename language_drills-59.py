# === Stage 59: Напоминания ===
# Project: LanguageDrills
from datetime import date


class Reminder:
    def __init__(self, word_id, deadline):
        self.word_id = word_id
        self.deadline = deadline

    @property
    def overdue(self):
        return self.deadline < date.today()

    def __repr__(self):
        return f"Reminder(word_id={self.word_id}, deadline={self.deadline}, overdue={self.overdue})"


def create_reminders(words):
    reminders = []
    for word in words:
        deadline = word.get("due_date")
        if deadline is not None:
            reminders.append(Reminder(word.get("id"), deadline))
    return reminders


def get_overdue_reminders(reminders, today=None):
    today = today or date.today()
    return [reminder for reminder in reminders if reminder.overdue and reminder.deadline <= today]


def get_due_today_reminders(reminders, today=None):
    today = today or date.today()
    return [reminder for reminder in reminders if reminder.deadline == today]


def list_overdue_reminders(reminders, today=None):
    overdue = get_overdue_reminders(reminders, today)
    if not overdue:
        return []
    result = []
    for reminder in overdue:
        days = (today - reminder.deadline).days
        if days == 0:
            result.append(f"Word #{reminder.word_id}: due today ({reminder.deadline.isoformat()})")
        elif days == 1:
            result.append(f"Word #{reminder.word_id}: overdue by 1 day ({reminder.deadline.isoformat()})")
        else:
            result.append(f"Word #{reminder.word_id}: overdue by {days} days ({reminder.deadline.isoformat()})")
    return result


def remove_overdue_reminders(reminders):
    remaining = [reminder for reminder in reminders if not reminder.overdue]
    removed = len(reminders) - len(remaining)
    return remaining, removed


if __name__ == "__main__":
    sample_words = [
        {"id": 1, "word": "apple", "language": "en", "due_date": date(2024, 1, 1)},
        {"id": 2, "word": "banana", "language": "en", "due_date": date(2024, 1, 2)},
        {"id": 3, "word": "cherry", "language": "en", "due_date": date(2025, 1, 1)},
    ]

    reminders = create_reminders(sample_words)
    print("All reminders:", reminders)

    overdue = list_overdue_reminders(reminders)
    print("Overdue reminders:", overdue)

    due_today = get_due_today_reminders(reminders)
    print("Due today:", due_today)

    remaining, removed = remove_overdue_reminders(reminders)
    print(f"Removed {removed} reminders, remaining: {remaining}")
