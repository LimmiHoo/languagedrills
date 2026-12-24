# === Stage 44: Отчёт в Markdown ===
# Project: LanguageDrills
def export_report_markdown(report):
    """
    Export a training report as a Markdown table.
    Accepts a dict with keys 'title', 'summary', 'rows' (list of lists)
    and returns a Markdown-formatted string.
    """
    lines = []
    if not report:
        return "# LanguageDrills Report\n\n_No data available._\n"

    title = report.get("title", "LanguageDrills Report")
    summary = report.get("summary", "")
    rows = report.get("rows", [])

    lines.append("# " + title)
    lines.append("")
    if summary:
        lines.append(summary)
        lines.append("")

    if not rows:
        lines.append("_No records._")
        return "\n".join(lines) + "\n"

    header = rows[0]
    table = ["| " + " | ".join(header) + " |",
             "| " + " | ".join(["---"] * len(header)) + " |"]
    for row in rows[1:]:
        cells = []
        for cell in row:
            if cell is None:
                cells.append("")
            else:
                cells.append(str(cell))
        table.append("| " + " | ".join(cells) + " |")

    lines.extend(table)
    return "\n".join(lines) + "\n"
