# === Stage 35: Экспорт в JSON ===
# Project: LanguageDrills
import json


def serialize_entities(entities, indent=2, sort_keys=True):
    """Serialize a list of entities to a JSON string with indentation and sorted keys.

    Each entity must be a dict. The list is converted to a JSON array, and each
    entity is converted to a JSON object with sorted keys.
    """
    if not isinstance(entities, list):
        raise TypeError("entities must be a list")

    serialized = []
    for index, entity in enumerate(entities):
        if not isinstance(entity, dict):
            raise TypeError(f"entity at index {index} must be a dict")
        serialized.append(json.dumps(entity, indent=indent, sort_keys=sort_keys, ensure_ascii=False))

    return "[" + ", ".join(serialized) + "]"
