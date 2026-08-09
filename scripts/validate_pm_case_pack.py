"""Validate the SQL-to-PRD interview case pack and its evidence paths."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"id", "interview_question", "observation", "hypothesis", "decision", "metric_contract", "evidence_refs", "data_status"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/sample/pm_case_pack.json"))
    parser.add_argument("--output", type=Path, default=Path("output/pm_case_pack_report.md"))
    args = parser.parse_args()
    errors: list[str] = []
    try:
        entries = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        entries = []
        errors.append(f"input error: {exc}")
    if not isinstance(entries, list) or len(entries) != 6:
        errors.append(f"expected exactly 6 cases, found {len(entries) if isinstance(entries, list) else 'invalid'}")
    seen: set[str] = set()
    for index, entry in enumerate(entries if isinstance(entries, list) else [], start=1):
        if not isinstance(entry, dict):
            errors.append(f"case {index}: must be an object")
            continue
        errors.extend(f"case {index}: missing {field}" for field in sorted(REQUIRED - set(entry)))
        case_id = str(entry.get("id", "")).strip()
        if not case_id or case_id in seen:
            errors.append(f"case {index}: missing or duplicate id")
        seen.add(case_id)
        if "VERIFY BEFORE CLAIM" not in str(entry.get("data_status", "")):
            errors.append(f"case {index}: data_status must keep VERIFY BEFORE CLAIM")
        for field in ("observation", "hypothesis", "decision", "metric_contract"):
            if not str(entry.get(field, "")).strip():
                errors.append(f"case {index}: empty {field}")
        refs = entry.get("evidence_refs", [])
        if not isinstance(refs, list) or not refs:
            errors.append(f"case {index}: evidence_refs must be non-empty")
        else:
            for ref in refs:
                if not (ROOT / str(ref)).exists():
                    errors.append(f"case {index}: missing evidence path {ref}")
    lines = [
        "# SQL PM Case Pack Report",
        "",
        "> OFFLINE REFERENCE CHECK. Cases connect sample SQL to proposed product decisions; no product result is claimed.",
        "",
        f"- Cases: {len(entries) if isinstance(entries, list) else 0}",
        f"- Validation errors: {len(errors)}",
        "",
        "| Case | Evidence references | Status |",
        "| --- | ---: | --- |",
    ]
    for entry in entries if isinstance(entries, list) else []:
        lines.append(f"| {entry.get('id', 'unknown')} | {len(entry.get('evidence_refs', [])) if isinstance(entry.get('evidence_refs'), list) else 0} | {'PASS' if not errors else 'SEE ERRORS'} |")
    if errors:
        lines += ["", "## Errors", ""]
        lines.extend(f"- {error}" for error in errors)
    else:
        lines += ["", "All six cases separate observation, hypothesis, decision, and metric contract with existing evidence references."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: cases={len(entries) if isinstance(entries, list) else 0} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
