"""Validate the local-only SQL-to-PRD PM case review workspace."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


LOCAL_FIELDS = (
    "sql_attempt",
    "checker_command",
    "checker_result",
    "personal_observation",
    "personal_hypothesis",
    "personal_decision",
    "personal_metric_contract",
    "tradeoff",
    "evidence_location",
    "next_validation",
    "confidence",
    "stop_reason",
)
FORMAL_FIELDS = ("observation", "hypothesis", "decision", "metric_contract", "data_status")
ROOT = Path(__file__).resolve().parents[1]
SECRET_PATTERN = re.compile(
    r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)",
    re.I,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the SQL-to-PRD case review workspace")
    parser.add_argument("--html", type=Path, default=Path("app/pm_case_review_workspace.html"))
    parser.add_argument("--input", type=Path, default=Path("data/sample/pm_case_pack.json"))
    parser.add_argument("--output", type=Path, default=Path("output/pm_case_review_workspace_report.md"))
    args = parser.parse_args()
    errors: list[str] = []
    page = args.html.read_text(encoding="utf-8") if args.html.exists() else ""
    markers = (
        "SQL TO PRD / CASE REVIEW",
        "PUBLIC SAMPLE DATA / PERSONAL REWRITE REQUIRED",
        "data/sample/pm_case_pack.json",
        "formal case-pack fields and data status remain unchanged",
        "localStorage",
        "sql-to-prd-case-drafts:v1",
        "Export local case drafts",
        "personal answer remains separate",
    )
    for marker in markers:
        if marker.lower() not in page.lower():
            errors.append(f"missing workspace marker: {marker}")
    for field in LOCAL_FIELDS:
        if f'data-local-field="{field}"' not in page:
            errors.append(f"local field not rendered: {field}")
    if "innerHTML" in page:
        errors.append("workspace must use text-safe DOM updates")
    if re.search(r"fetch\s*\(|XMLHttpRequest|navigator\.sendBeacon|/v1/|https?://api\.", page, re.I):
        errors.append("workspace must not call external APIs")
    if "drills/reference" in page.lower():
        errors.append("reference SQL must not be exposed in the workspace")
    for field in FORMAL_FIELDS:
        if re.search(rf'<(?:input|textarea|select)[^>]+data-local-field=["\']{re.escape(field)}["\']', page, re.I):
            errors.append(f"formal case field must remain read-only: {field}")
    if SECRET_PATTERN.search(page):
        errors.append("secret-like material detected")
    try:
        cases = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        cases = []
        errors.append(f"input error: {exc}")
    if not isinstance(cases, list) or len(cases) != 6:
        errors.append(f"expected exactly 6 PM cases, found {len(cases) if isinstance(cases, list) else 'invalid'}")
        cases = cases if isinstance(cases, list) else []
    expected_ids = {str(case.get("id", "")) for case in cases}
    cards = set(re.findall(r'<article class="case-card" data-case-card data-case-id="([^"]+)"', page))
    if cards != expected_ids:
        errors.append(f"workspace cards do not match case IDs: expected={len(expected_ids)} found={len(cards)}")
    for index, case in enumerate(cases, start=1):
        if "VERIFY BEFORE CLAIM" not in str(case.get("data_status", "")):
            errors.append(f"case {index}: data boundary missing")
        for field in ("observation", "hypothesis", "decision", "metric_contract"):
            if not str(case.get(field, "")).strip():
                errors.append(f"case {index}: empty formal field {field}")
        refs = case.get("evidence_refs", [])
        if not isinstance(refs, list) or not refs:
            errors.append(f"case {index}: evidence_refs must be non-empty")
        else:
            for ref in refs:
                if not (ROOT / str(ref)).exists():
                    errors.append(f"case {index}: missing evidence path {ref}")

    lines = [
        "# PM Case Review Workspace Report",
        "",
        "> OFFLINE PRACTICE CONTRACT. This workspace keeps personal SQL and product reasoning separate from the formal public-sample case pack.",
        "",
        f"- PM cases: {len(cases)}",
        f"- Local candidate fields: {len(LOCAL_FIELDS)}",
        "- Reference SQL exposed: no",
        "- Automatic answer generation: unavailable",
        "- Formal case-pack editor: unavailable",
        "- Practice-log update: unavailable",
        "- Resume/result claim: unavailable",
        "- Personal rewrite: TODO",
        f"- Validation errors: {len(errors)}",
    ]
    if errors:
        lines += ["", "## Errors", ""] + [f"- {error}" for error in errors]
    else:
        lines += ["", "All six cases keep formal evidence read-only and reference SQL out of the browser workspace. Personal SQL and human review remain required."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: cases={len(cases)} cards={len(cards)} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
