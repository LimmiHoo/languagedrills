# === Stage 24: Топ записей ===
# Project: LanguageDrills
"""Top-N word records by a selected field.

A self-contained module for LanguageDrills that selects the N records
with the highest value of a given attribute and returns them sorted.
Only the Python standard library is used.
"""

from collections import Counter


def top_n_by_field(records, field, n=5):
    """Return the n records with the greatest value of ``field``.

    Parameters
    ----------
    records : iterable
        An iterable of word records. Each record must expose the
        ``field`` attribute (or ``field`` as a key when it is a mapping).
    field : str
        The name of the attribute to rank by.
    n : int
        How many records to keep. Must be a positive integer.

    Returns
    -------
    list
        A new list containing up to ``n`` records, ordered from the
        highest to the lowest value. Records that compare equal are
        ordered by their original position so the result stays stable.
    """
    if n <= 0:
        return []

    try:
        n = int(n)
    except (TypeError, ValueError):
        return []

    keys = []
    for index, record in enumerate(records):
        if isinstance(record, Mapping):
            value = record.get(field, 0)
        else:
            value = getattr(record, field, 0)
        if value is None:
            value = 0
        keys.append((value, index, record))

    keys.sort(key=lambda item: (-item[0], item[1]))

    return [record for _, _, record in keys[:n]]


def top_n_field_values(records, field, n=5):
    """Return the n most frequent values of ``field`` across records.

    The function counts how often each value appears using ``Counter``
    and returns the values ordered from most to least frequent.
    """
    if n <= 0:
        return []

    try:
        n = int(n)
    except (TypeError, ValueError):
        return []

    counter = Counter()
    for record in records:
        if isinstance(record, Mapping):
            value = record.get(field, None)
        else:
            value = getattr(record, field, None)
        if value is None:
            continue
        counter[value] += 1

    return counter.most_common(n)
