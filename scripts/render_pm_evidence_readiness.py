"""Render a PM evidence-readiness report without promoting candidate work."""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


SECRET_PATTERN = re.compile(r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)", re.I)


def read_json(path: Path) -> tuple[list[dict[str, object]], list[str]]:
    errors: list[str] = []
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [], [f"case pack input error: {exc}"]
    if not isinstance(value, list):
        errors.append("case pack must be a list")
        return [], errors
    return [row for row in value if isinstance(row, dict)], errors


def read_csv(path: Path, name: str) -> tuple[list[dict[str, str]], list[str]]:
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle)), []
    except (OSError, csv.Error) as exc:
        return [], [f"{name} input error: {exc}"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Render PM evidence readiness")
    parser.add_argument("--cases", type=Path, default=Path("data/sample/pm_case_pack.json"))
    parser.add_argument("--log", type=Path, default=Path("data/sample/sql_practice_log.csv"))
    parser.add_argument("--diary", type=Path, default=Path("data/sample/usage_diary_template.csv"))
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, default=Path("output/pm_evidence_readiness.md"))
    args = parser.parse_args()
    errors: list[str] = []
    cases, case_errors = read_json(args.cases)
    errors.extend(case_errors)
    log_rows, log_errors = read_csv(args.log, "SQL practice log")
    errors.extend(log_errors)
    diary_rows, diary_errors = read_csv(args.diary, "usage diary")
    errors.extend(diary_errors)
    if len(cases) != 6:
        errors.append(f"expected 6 PM cases, found {len(cases)}")
    if len(log_rows) != 40:
        errors.append(f"expected 40 SQL practice rows, found {len(log_rows)}")
    if len(diary_rows) != 14:
        errors.append(f"expected 14 diary rows, found {len(diary_rows)}")
    checked = sum(row.get("attempt_status", "") == "CHECKED" for row in log_rows)
    rewrite_required = sum(row.get("attempt_status", "") == "PERSONAL_REWRITE_REQUIRED" for row in log_rows)
    diary_completed = sum(row.get("status", "") == "CHECKED" for row in diary_rows)
    case_rows: list[dict[str, object]] = []
    for index, case in enumerate(cases, start=1):
        case_id = str(case.get("id", f"case-{index}"))
        refs = case.get("evidence_refs", [])
        if not isinstance(refs, list):
            refs = []
        missing = [str(ref) for ref in refs if not (args.root / str(ref)).exists()]
        if missing:
            errors.append(f"{case_id}: missing evidence refs {', '.join(missing)}")
        if "VERIFY BEFORE CLAIM" not in str(case.get("data_status", "")):
            errors.append(f"{case_id}: missing VERIFY BEFORE CLAIM marker")
        case_rows.append(
            {
                "id": case_id,
                "question": str(case.get("interview_question", "")),
                "refs": len(refs),
                "missing": len(missing),
                "case_status": "PACKAGED / PERSONAL REHEARSAL REQUIRED" if not missing else "BLOCKED / MISSING REFERENCE",
            }
        )
    all_text = " ".join(str(value) for case in cases for value in case.values())
    if SECRET_PATTERN.search(all_text):
        errors.append("secret-like material detected in case pack")
    overall = "READY FOR PERSONAL REHEARSAL" if not errors and checked > 0 and diary_completed > 0 else "BLOCKED / HUMAN EVIDENCE REQUIRED"
    lines = [
        "# PM Evidence Readiness Report",
        "",
        "> OFFLINE PM GATE. This report proves packaging and evidence-path correspondence only; it does not prove SQL skill, product usage, user outcomes, or resume metrics.",
        "",
        f"- Overall status: **{overall}**",
        f"- PM cases: {len(cases)}/6 with source-linked decision framing",
        f"- SQL practice rows checked by candidate: {checked}/40",
        f"- SQL rows requiring personal rewrite: {rewrite_required}",
        f"- Usage diary rows marked CHECKED: {diary_completed}/14",
        f"- Validation errors: {len(errors)}",
        "- Data status: PUBLIC SAMPLE DATA / VERIFY BEFORE CLAIM",
        "",
        "## Case Queue",
        "",
        "| Case | Interview question | Evidence refs | Missing refs | Status |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    for row in case_rows:
        question = row["question"].replace("|", "\\|")
        lines.append(f"| {row['id']} | {question} | {row['refs']} | {row['missing']} | {row['case_status']} |")
    lines += [
        "",
        "## Human Promotion Gates",
        "",
        "- Write and check SQL answers independently; keep reference SQL out of the candidate packet.",
        "- Run the 14-day product diary with dated personal observations; do not infer retention from the template.",
        "- Add a personal Observation and Decision only after reviewing the checker output and source evidence.",
        "- Keep the resume gate blocked until the evidence ledger, claim registry, and human review agree.",
        "",
    ]
    if errors:
        lines += ["## Errors", ""] + [f"- {error}" for error in errors]
    else:
        lines.append("Case-pack references are present; personal SQL, diary, and claim promotion remain intentionally blocked.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: cases={len(cases)} checked={checked} diary={diary_completed} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
