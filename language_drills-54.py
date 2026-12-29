# === Stage 54: Режим dry-run ===
# Project: LanguageDrills
def describe_changes(operation, changes):
    """Return a human-readable description of changes for --dry-run mode."""
    if not changes:
        return "No changes."
    lines = [operation + ":"]
    for key, value in changes.items():
        if isinstance(value, dict):
            old = value.get("old")
            new = value.get("new")
            lines.append(f"  {key}: {old} -> {new}")
        else:
            lines.append(f"  {key}: {value}")
    return "\n".join(lines)


def build_dry_run_message(operation, entity_name, changes):
    """Build a --dry-run report line for a single entity."""
    action = "Would " + operation
    return f"{action} {entity_name}:\n{describe_changes(operation, changes)}"


def format_dry_run_report(operation, entities_changes):
    """Format a full --dry-run report from a list of per-entity change dicts."""
    if not entities_changes:
        return "No changes."
    report = [f"--dry-run {operation}--"]
    for entity_name, changes in entities_changes.items():
        report.append(build_dry_run_message(operation, entity_name, changes))
    return "\n".join(report)


def apply_or_report(operation, entity_name, changes, dry_run=False):
    """Apply changes or return a dry-run description, depending on the flag."""
    if dry_run:
        return build_dry_run_message(operation, entity_name, changes)
    for key, value in changes.items():
        if isinstance(value, dict):
            if "old" in value and value["old"] is not None:
                entity[key] = value["new"]
        else:
            entity[key] = value
    return f"Applied {operation} {entity_name}."
