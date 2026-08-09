"""Validate cockpit boundaries without executing or exposing reference SQL."""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the SQL practice cockpit")
    parser.add_argument("--log", type=Path, default=Path("data/sample/sql_practice_log.csv"))
    parser.add_argument("--html", type=Path, default=Path("output/sql_practice_cockpit.html"))
    parser.add_argument("--output", type=Path, default=Path("output/sql_practice_cockpit_report.md"))
    args = parser.parse_args()
    errors: list[str] = []
    page = args.html.read_text(encoding="utf-8") if args.html.exists() else ""
    if not page:
        errors.append("missing or empty cockpit HTML")
    if "SQL Practice Cockpit" not in page:
        errors.append("missing cockpit title")
    if "PERSONAL PRACTICE REQUIRED" not in page or "OFFLINE PRACTICE CONTRACT" not in page:
        errors.append("missing practice boundary labels")
    if "reference sql is intentionally excluded" not in page.lower():
        errors.append("missing reference SQL exclusion notice")
    ids = re.findall(r'class="question-card" data-id="(Q\d{2})"', page)
    if len(ids) != 40 or len(set(ids)) != 40:
        errors.append(f"expected 40 unique question cards, found {len(ids)}")
    if "innerHTML" in page:
        errors.append("cockpit should not write user content with innerHTML")
    if "drills/reference/" not in page:
        errors.append("checker command template is missing")
    try:
        with args.log.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        expected_ids = {row["question_id"] for row in rows}
        if set(ids) != expected_ids:
            errors.append("cockpit question IDs do not match practice log")
        for reference in sorted(Path("drills/reference").glob("*.sql")):
            source = reference.read_text(encoding="utf-8").strip()
            if source and source in page:
                errors.append(f"reference SQL content leaked into HTML: {reference.name}")
    except (OSError, csv.Error) as exc:
        errors.append(f"input error: {exc}")
    lines = [
        "# SQL Practice Cockpit Report",
        "",
        "> OFFLINE UI BOUNDARY. The cockpit stores drafts locally and never loads reference SQL into the page.",
        "",
        f"- Question cards: {len(ids)}/40",
        f"- Validation errors: {len(errors)}",
        "- Reference SQL content: excluded",
        "- Automatic CHECKED transition: unavailable",
        "",
    ]
    if errors:
        lines += ["## Errors", ""] + [f"- {error}" for error in errors]
    else:
        lines.append("No boundary errors found.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: cards={len(ids)} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
