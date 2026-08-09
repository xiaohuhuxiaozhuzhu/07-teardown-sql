"""Validate independent SQL practice metadata without reading reference SQL."""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
from pathlib import Path


REQUIRED = {"question_id", "category", "prompt", "attempt_status", "attempted_at", "answer_path", "checker_command", "self_confidence", "observation", "decision", "data_status"}
ALLOWED_STATUS = {"TODO", "PERSONAL_REWRITE_REQUIRED", "PERSONAL_DRAFT", "CHECKED", "BLOCKED"}
SECRET_PATTERN = re.compile(r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)", re.I)


def parse_questions(path: Path) -> dict[str, str]:
    questions: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^(\d+)\.\s+(.*)$", line.strip())
        if match:
            questions[f"Q{int(match.group(1)):02d}"] = match.group(2)
    return questions


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate SQL practice log status and evidence fields")
    parser.add_argument("--questions", type=Path, default=Path("drills/questions.md"))
    parser.add_argument("--log", type=Path, default=Path("data/sample/sql_practice_log.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/sql_practice_log_report.md"))
    args = parser.parse_args()
    errors: list[str] = []
    expected = parse_questions(args.questions)
    try:
        with args.log.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            fields = set(reader.fieldnames or [])
            errors.extend(f"missing column: {name}" for name in sorted(REQUIRED - fields))
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        rows = []
        errors.append(f"input error: {exc}")
    if len(rows) != 40:
        errors.append(f"expected 40 log rows, found {len(rows)}")
    seen: set[str] = set()
    counts = {status: 0 for status in ALLOWED_STATUS}
    for line_number, row in enumerate(rows, start=2):
        qid = row.get("question_id", "").strip()
        status = row.get("attempt_status", "").strip()
        seen.add(qid)
        counts[status] = counts.get(status, 0) + 1
        if qid not in expected:
            errors.append(f"line {line_number}: unknown question_id {qid}")
        elif row.get("prompt", "").strip() != expected[qid]:
            errors.append(f"line {line_number}: prompt mismatch for {qid}")
        if status not in ALLOWED_STATUS:
            errors.append(f"line {line_number}: invalid attempt_status {status}")
        if "PERSONAL PRACTICE REQUIRED" not in row.get("data_status", ""):
            errors.append(f"line {line_number}: keep PERSONAL PRACTICE REQUIRED boundary")
        if status == "CHECKED":
            if not Path(row.get("answer_path", "")).exists():
                errors.append(f"line {line_number}: CHECKED answer_path does not exist")
            try:
                dt.datetime.fromisoformat(row.get("attempted_at", "").replace("Z", "+00:00"))
            except ValueError:
                errors.append(f"line {line_number}: CHECKED attempted_at must be ISO-8601")
            try:
                confidence = int(row.get("self_confidence", ""))
                if confidence < 1 or confidence > 5:
                    raise ValueError
            except ValueError:
                errors.append(f"line {line_number}: CHECKED self_confidence must be 1-5")
            for field in ("observation", "decision"):
                if not row.get(field, "").strip() or row.get(field, "").startswith("TODO"):
                    errors.append(f"line {line_number}: CHECKED row needs personal {field}")
        if SECRET_PATTERN.search(" ".join(row.values())):
            errors.append(f"line {line_number}: secret-like material detected")
    missing = sorted(set(expected) - seen)
    errors.extend(f"missing log row: {qid}" for qid in missing)
    checked = counts.get("CHECKED", 0)
    lines = [
        "# SQL Practice Log Report",
        "",
        "> OFFLINE PRACTICE CONTRACT. Existing answer files marked PERSONAL_REWRITE_REQUIRED are not treated as independent candidate work.",
        "",
        f"- Questions: {len(rows)}/40",
        f"- Checked by candidate: {checked}",
        f"- Personal rewrite required: {counts.get('PERSONAL_REWRITE_REQUIRED', 0)}",
        f"- TODO: {counts.get('TODO', 0)}",
        f"- Validation errors: {len(errors)}",
        "",
        "| Status | Count |",
        "| --- | ---: |",
    ]
    for status in ("CHECKED", "PERSONAL_DRAFT", "PERSONAL_REWRITE_REQUIRED", "TODO", "BLOCKED"):
        lines.append(f"| {status} | {counts.get(status, 0)} |")
    if errors:
        lines += ["", "## Errors", ""]
        lines.extend(f"- {error}" for error in errors)
    else:
        lines += ["", "No answer contents or reference SQL were read; only practice metadata and candidate-owned fields were checked."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: rows={len(rows)} checked={checked} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
