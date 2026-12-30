# === Stage 60: Тесты основных операций ===
# Project: LanguageDrills
import unittest

from language_drills.model.entity_word import Word
from language_drills.model.entity_repeat import Repeat


class TestWordCreation(unittest.TestCase):
    def setUp(self):
        self.word = Word(word="hello", language="en", level=1, next_date=None)

    def test_word_defaults(self):
        self.assertEqual(self.word.word, "hello")
        self.assertEqual(self.word.language, "en")
        self.assertEqual(self.word.level, 1)
        self.assertIsNone(self.word.next_date)

    def test_word_with_next_date(self):
        word = Word(word="привет", language="ru", level=2, next_date="2025-01-10")
        self.assertEqual(word.next_date, "2025-01-10")


class TestWordEditing(unittest.TestCase):
    def setUp(self):
        self.word = Word(word="hello", language="en", level=1, next_date=None)

    def test_edit_word(self):
        self.word.word = "hi"
        self.assertEqual(self.word.word, "hi")

    def test_edit_language(self):
        self.word.language = "es"
        self.assertEqual(self.word.language, "es")

    def test_edit_level(self):
        self.word.level = 5
        self.assertEqual(self.word.level, 5)

    def test_edit_next_date(self):
        self.word.next_date = "2025-02-01"
        self.assertEqual(self.word.next_date, "2025-02-01")

    def test_edit_multiple_fields(self):
        self.word.word = "goodbye"
        self.word.language = "fr"
        self.word.level = 3
        self.word.next_date = "2025-03-15"
        self.assertEqual(self.word.word, "goodbye")
        self.assertEqual(self.word.language, "fr")
        self.assertEqual(self.word.level, 3)
        self.assertEqual(self.word.next_date, "2025-03-15")


class TestWordRepeatAssociation(unittest.TestCase):
    def setUp(self):
        self.word = Word(word="hello", language="en", level=1, next_date=None)
        self.repeat = Repeat(word=self.word, interval=1)

    def test_repeat_binds_word(self):
        self.assertIs(self.repeat.word, self.word)

    def test_repeat_interval(self):
        self.assertEqual(self.repeat.interval, 1)


if __name__ == "__main__":
    unittest.main()
