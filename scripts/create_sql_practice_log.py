"""Create a metadata-only log for 40 SQL practice questions."""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


FIELDS = ("question_id", "category", "prompt", "attempt_status", "attempted_at", "answer_path", "checker_command", "self_confidence", "observation", "decision", "data_status")


def category(number: int) -> str:
    if number <= 10:
        return "aggregation"
    if number <= 20:
        return "joins-and-text"
    if number <= 30:
        return "windows-and-cohorts"
    if number <= 34:
        return "funnels-and-experiments"
    return "taxonomy-and-changelog"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a SQL practice log without copying SQL answers")
    parser.add_argument("--questions", type=Path, default=Path("drills/questions.md"))
    parser.add_argument("--answers", type=Path, default=Path("drills/answers"))
    parser.add_argument("--output", type=Path, default=Path("data/sample/sql_practice_log.csv"))
    args = parser.parse_args()
    questions: list[tuple[int, str]] = []
    for line in args.questions.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^(\d+)\.\s+(.*)$", line.strip())
        if match:
            questions.append((int(match.group(1)), match.group(2)))
    rows = []
    for number, prompt in questions:
        answer_path = args.answers / f"q{number:02d}.sql"
        has_answer = answer_path.exists()
        rows.append({
            "question_id": f"Q{number:02d}",
            "category": category(number),
            "prompt": prompt,
            "attempt_status": "PERSONAL_REWRITE_REQUIRED" if has_answer else "TODO",
            "attempted_at": "TODO",
            "answer_path": str(answer_path).replace("\\", "/") if has_answer else "TODO",
            "checker_command": f"py -3 scripts/check_answer.py --candidate drills/answers/q{number:02d}.sql --reference drills/reference/q{number:02d}.sql" if has_answer else "TODO: run checker after personal answer",
            "self_confidence": "TODO",
            "observation": "TODO: record what the query shows",
            "decision": "TODO: connect the result to a product decision",
            "data_status": "PUBLIC SAMPLE DATA / PERSONAL PRACTICE REQUIRED",
        })
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {args.output}: questions={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
