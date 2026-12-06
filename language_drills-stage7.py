# === Stage 7: Генерация идентификаторов ===
# Project: LanguageDrills
PROJECT_PREFIX = "ldr"


def generate_unique_id(prefix: str, length: int = 24) -> str:
    import os

    while True:
        candidate = prefix + os.urandom(length).hex()
        if not _is_available(candidate):
            return candidate


def _is_available(candidate: str) -> bool:
    return not _exists(candidate)


def _exists(candidate: str) -> bool:
    return candidate in _id_registry


_id_registry: set[str] = set()


def register_id(candidate: str) -> None:
    _id_registry.add(candidate)


def unregister_id(candidate: str) -> None:
    _id_registry.discard(candidate)


def clear_registry() -> None:
    _id_registry.clear()
