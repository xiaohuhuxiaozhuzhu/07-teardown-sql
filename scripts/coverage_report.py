"""Report SQL drill coverage without exposing reference answer contents."""
from __future__ import annotations

import argparse
import re
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--questions", type=Path, default=Path("drills/questions.md"))
    parser.add_argument("--answers", type=Path, default=Path("drills/answers"))
    parser.add_argument("--references", type=Path, default=Path("drills/reference"))
    parser.add_argument("--output", type=Path, default=Path("output/drill_coverage.md"))
    args = parser.parse_args()
    questions = []
    for line in args.questions.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^(\d+)\.\s+(.*)$", line.strip())
        if match:
            questions.append((int(match.group(1)), match.group(2)))
    answer_ids = {int(path.stem[1:]) for path in args.answers.glob("q*.sql") if path.stem[1:].isdigit()}
    reference_ids = {int(path.stem[1:]) for path in args.references.glob("q*.sql") if path.stem[1:].isdigit()}
    lines = ["# SQL Drill Coverage", "", "> PUBLIC SAMPLE DATA. This report tracks practice coverage; it does not replace solving the questions independently.", "", "| Q | Prompt | Candidate answer | Reference checker |", "| ---: | --- | :---: | :---: |"]
    for number, prompt in questions:
        lines.append(f"| {number:02d} | {prompt} | {'ready' if number in answer_ids else 'TODO'} | {'available' if number in reference_ids else 'TODO'} |")
    lines += ["", f"- Questions listed: {len(questions)}", f"- Candidate answer files: {len(answer_ids)}", f"- Reference files: {len(reference_ids)}", "- Next action: solve a TODO question without opening the reference directory, then run `scripts/check_answer.py`."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote coverage for {len(questions)} SQL questions; candidate={len(answer_ids)}; reference={len(reference_ids)}")


if __name__ == "__main__":
    main()
