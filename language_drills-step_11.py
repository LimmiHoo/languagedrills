# === Stage 11: Теги ===
# Project: LanguageDrills
from datetime import date


class Tag:
    def __init__(self, name):
        self.name = name
        self.count = 0

    def __eq__(self, other):
        return isinstance(other, Tag) and other.name == self.name

    def __hash__(self):
        return hash(("tag", self.name))

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Tag({self.name!r})"


class TagManager:
    def __init__(self):
        self._tags = {}

    def add(self, word, tag_name):
        tag = self._tags.get(tag_name)
        if tag is None:
            tag = Tag(tag_name)
            self._tags[tag_name] = tag
        tag.count += 1
        word.tags.add(tag)

    def remove(self, word, tag_name):
        tag = self._tags.get(tag_name)
        if tag is not None and tag in word.tags:
            word.tags.discard(tag)
            tag.count = max(0, tag.count - 1)

    def search(self, tag_name):
        tag = self._tags.get(tag_name)
        if tag is None:
            return []
        return [word for word in tag.words if tag in word.tags]

    def get_or_create(self, tag_name):
        tag = self._tags.get(tag_name)
        if tag is None:
            tag = Tag(tag_name)
            self._tags[tag_name] = tag
        return tag


class Word:
    def __init__(self, word, language, level, next_review_date):
        self.word = word
        self.language = language
        self.level = level
        self.next_review_date = next_review_date
        self.tags = set()

    def has_tag(self, tag_name):
        tag = self._find_tag(tag_name)
        return tag is not None and tag in self.tags

    def _find_tag(self, tag_name):
        for tag in self.tags:
            if tag.name == tag_name:
                return tag
        return None

    def add_tag(self, tag_name):
        tag = TagManager().get_or_create(tag_name)
        self.tags.add(tag)

    def remove_tag(self, tag_name):
        tag = self._find_tag(tag_name)
        if tag is not None:
            self.tags.discard(tag)
