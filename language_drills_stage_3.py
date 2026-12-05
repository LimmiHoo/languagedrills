# === Stage 3: Хранилище в памяти ===
# Project: LanguageDrills
from datetime import date


class Word:
    def __init__(self, word, language, level, next_review=None):
        self.id = None
        self.word = word
        self.language = language
        self.level = level
        self.next_review = next_review or date.today()

    def __repr__(self):
        return "Word(id=%r, word=%r, language=%r, level=%r, next_review=%r)" % (
            self.id, self.word, self.language, self.level, self.next_review,
        )


class WordStore:
    def __init__(self):
        self._words = {}

    def add(self, word):
        if word.id is not None:
            if word.id in self._words:
                raise ValueError("Word id %r already exists" % word.id)
            self._words[word.id] = word
        else:
            word.id = self._next_id()
            self._words[word.id] = word
        return word

    def get(self, word_id):
        try:
            return self._words[word_id]
        except KeyError:
            raise KeyError("Word %r not found" % word_id)

    def list(self):
        return list(self._words.values())

    def __len__(self):
        return len(self._words)

    def __contains__(self, word_id):
        return word_id in self._words

    @staticmethod
    def _next_id():
        counter = getattr(WordStore, "_counter", 0)
        counter += 1
        return counter
