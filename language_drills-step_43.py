# === Stage 43: Миграции схемы ===
# Project: LanguageDrills
import copy
from datetime import date


class MigrationError(Exception):
    pass


class Migration:
    def __init__(self, name, source_version, target_version, func):
        self.name = name
        self.source_version = source_version
        self.target_version = target_version
        self.func = func

    def migrate(self, schema):
        self.func(copy.deepcopy(schema))
        return schema


def build_migration_chain(scheme):
    chain = []
    for step in scheme:
        if step[0] != scheme[0][0]:
            raise MigrationError(
                "Chain must start at the scheme's initial version: "
                + str(scheme[0][0])
            )
        if step[1] != step[0]:
            raise MigrationError(
                "Migration step cannot jump from "
                + str(step[0])
                + " to "
                + str(step[1])
                + " (gap in the chain)"
            )
        chain.append(Migration(step[1], step[0], step[1], step[2]))
    return chain


def apply_migration_chain(chain, schema):
    current = copy.deepcopy(schema)
    for migration in chain:
        if migration.source_version != current["version"]:
            raise MigrationError(
                "Cannot apply '" + migration.name
                + "': current version is "
                + str(current["version"])
                + " but it expects "
                + str(migration.source_version)
            )
        current = migration.migrate(current)
    return current


LESSON_V1 = {
    "version": 1,
    "lessons": [
        {"id": 1, "title": "Greetings", "words": ["hello", "hi"]},
        {"id": 2, "title": "Numbers", "words": ["one", "two", "three"]},
    ],
}


def migrate_lesson_words_v1_to_v2(schema):
    schema["version"] = 2
    for lesson in schema["lessons"]:
        lesson["words"] = [{"word": w, "language": "en", "level": "A1"}
                           for w in lesson["words"]]


def migrate_lesson_words_v2_to_v3(schema):
    schema["version"] = 3
    for lesson in schema["lessons"]:
        for word in lesson["words"]:
            word["next_review"] = date.today()
            word["review_count"] = 0


CHAIN = build_migration_chain([
    (1, 2, migrate_lesson_words_v1_to_v2),
    (2, 3, migrate_lesson_words_v2_to_v3),
])


def migrate_schema(schema):
    return apply_migration_chain(CCHAIN := build_migration_chain([
        (1, 2, migrate_lesson_words_v1_to_v2),
        (2, 3, migrate_lesson_words_v2_to_v3),
    ]), schema)
