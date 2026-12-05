# === Stage 5: Связанная сущность ===
# Project: LanguageDrills
import datetime

class Repeat:
    def __init__(self, word_id, due_date):
        self.id = None
        self.word_id = word_id
        self.due_date = due_date

def add_repeat(word_id, due_date):
    if not word_id:
        raise ValueError("word_id is required")
    if not isinstance(due_date, datetime.date):
        raise TypeError("due_date must be a datetime.date instance")
    repeat = Repeat(word_id, due_date)
    repeat.id = _generate_id()
    return repeat

def _generate_id():
    counter = _get_counter()
    new_id = counter + 1
    _set_counter(new_id)
    return new_id

_counter_state = {"value": 0}

def _get_counter():
    return _counter_state["value"]

def _set_counter(value):
    _counter_state["value"] = value
