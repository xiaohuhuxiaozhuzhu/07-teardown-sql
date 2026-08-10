"""Validate the local-only 14-day product usage diary workspace."""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


LOCAL_FIELDS = (
    "date",
    "task_note",
    "friction_note",
    "evidence_found",
    "workaround",
    "product_hypothesis",
    "decision_note",
    "evidence_location",
    "stop_reason",
)
SECRET_PATTERN = re.compile(
    r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)",
    re.I,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the 14-day usage diary workspace")
    parser.add_argument("--html", type=Path, default=Path("app/usage_diary_workspace.html"))
    parser.add_argument("--input", type=Path, default=Path("data/sample/usage_diary_template.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/usage_diary_workspace_report.md"))
    args = parser.parse_args()

    errors: list[str] = []
    page = args.html.read_text(encoding="utf-8") if args.html.exists() else ""
    markers = (
        "AI PRODUCT TEARDOWN / 14-DAY USAGE DIARY",
        "PUBLIC SAMPLE DATA / PERSONAL 14-DAY USE REQUIRED",
        "data/sample/usage_diary_template.csv",
        "formal decision and data statuses remain read-only",
        "localStorage",
        'data-field="friction_note"',
        'data-field="evidence_location"',
        'data-field="stop_reason"',
    )
    for marker in markers:
        if marker.lower() not in page.lower():
            errors.append(f"missing workspace marker: {marker}")
    if "innerHTML" in page:
        errors.append("workspace must use text-safe DOM updates")
    if re.search(r"fetch\(|XMLHttpRequest|navigator\.sendBeacon|/v1/|https?://api\.", page, re.I):
        errors.append("workspace must not call external APIs")
    if re.search(r'data-field=["\'](?:decision_status|data_status|verified_status|resume_gate|metric_status)["\']', page, re.I):
        errors.append("workspace must not edit formal or resume status")
    if SECRET_PATTERN.search(page):
        errors.append("secret-like material detected")

    try:
        with args.input.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            rows = list(reader)
            fields = set(reader.fieldnames or [])
    except (OSError, csv.Error) as exc:
        rows, fields = [], set()
        errors.append(f"input error: {exc}")
    if len(rows) != 14:
        errors.append(f"expected exactly 14 diary rows, found {len(rows)}")
    for field in ("day", "task", "decision_status", "data_status"):
        if field not in fields:
            errors.append(f"missing input column: {field}")
    expected_days = {row.get("day", "") for row in rows}
    cards = set(re.findall(r'<article class="day-card" data-day="([^"]+)"', page))
    if cards != expected_days:
        errors.append(f"workspace cards do not match diary days: expected={len(expected_days)} found={len(cards)}")
    for field in sorted(fields):
        if field not in page:
            errors.append(f"diary field not rendered: {field}")
    for field in LOCAL_FIELDS:
        if f'data-field="{field}"' not in page:
            errors.append(f"local field not rendered: {field}")
    for row in rows:
        if "PUBLIC SAMPLE DATA" not in row.get("data_status", ""):
            errors.append(f"day {row.get('day')}: data boundary missing")

    lines = [
        "# Usage Diary Workspace Report",
        "",
        "> OFFLINE PRODUCT-RESEARCH CONTRACT. The 14-day diary is candidate-owned preparation and does not prove usage, retention, or product outcomes.",
        "",
        f"- Diary days: {len(rows)}",
        f"- Local observation fields: {len(LOCAL_FIELDS)}",
        "- Formal decision status editor: unavailable",
        "- Formal data status editor: unavailable",
        "- Automatic resume update: unavailable",
        f"- Validation errors: {len(errors)}",
        "- Personal 14-day use: TODO",
    ]
    if errors:
        lines += ["", "## Errors", ""] + [f"- {error}" for error in errors]
    else:
        lines += ["", "No workspace boundary errors found. Personal use and human review remain required."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: days={len(rows)} cards={len(cards)} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
