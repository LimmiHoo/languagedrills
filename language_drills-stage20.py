# === Stage 20: Недельный отчёт ===
# Project: LanguageDrills
def format_weekly_report(records):
    """
    Produce a weekly text report for word and review records.

    Each record is a dict with keys:
        'date'      (str)  e.g. '2025-01-13'
        'entity'    (str)  'word' or 'review'
        'type'      (str)  'word' or 'review'
        'text'      (str)  the word or phrase text
        'language'  (str)  the language name
        'level'     (str)  the difficulty level
        'due_date'  (str)  next review date for a word
        'due_time'  (str)  time spent on a review (e.g. '2m')
    """
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    header = ("Weekly Report".ljust(14) +
              "Mon".rjust(6) + "Tue".rjust(6) + "Wed".rjust(6) +
              "Thu".rjust(6) + "Fri".rjust(6) + "Sat".rjust(6) + "Sun".rjust(6))
    separator = (("-" * 14) +
                 ("-" * 6) + ("-" * 6) + ("-" * 6) +
                 ("-" * 6) + ("-" * 6) + ("-" * 6) + ("-" * 6))

    lines = [header, separator]

    for record in records:
        date = record.get('date', '')
        entity = record.get('entity', '')
        text = record.get('text', '')
        language = record.get('language', '')
        level = record.get('level', '')
        due_date = record.get('due_date', '')
        due_time = record.get('due_time', '')

        cell = ('%s' % date).ljust(14)
        if entity == 'word':
            cell += ('%s' % text).ljust(6)
            cell += ('%s' % language).rjust(6)
            cell += ('%s' % level).rjust(6)
            cell += ('%s' % due_date).rjust(6)
            cell += ('%s' % due_time).rjust(6)
            cell += ('%s' % 'w').rjust(6)
        else:
            cell += ('%s' % text).ljust(6)
            cell += ('%s' % language).rjust(6)
            cell += ('%s' % level).rjust(6)
            cell += ('%s' % due_date).rjust(6)
            cell += ('%s' % due_time).rjust(6)
            cell += ('%s' % 'r').rjust(6)

        lines.append(cell)

    lines.append(separator)
    lines.append("")
    lines.append("Legend: w = word, r = review")
    lines.append("")
    return "\n".join(lines)


if __name__ == '__main__':
    sample = [
        {'date': '2025-01-13', 'entity': 'word', 'text': 'apple',
         'language': 'en', 'level': 'A1', 'due_date': '2025-01-16',
         'due_time': '1m'},
        {'date': '2025-01-14', 'entity': 'review', 'text': 'apple',
         'language': 'en', 'level': 'A1', 'due_date': '2025-01-20',
         'due_time': '2m'},
    ]
    print(format_weekly_report(sample))
