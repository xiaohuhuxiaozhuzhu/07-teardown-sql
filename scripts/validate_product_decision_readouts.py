"""Validate the six SQL-to-product decision readouts without promoting outcomes."""
from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_IDS = [f"{index:02d}" for index in range(1, 7)]
REQUIRED_LABELS = [
    "Problem",
    "Observation",
    "Hypothesis",
    "Decision",
    "Trade-off",
    "Metric contract",
    "Guardrail",
    "Instrumentation",
    "Failure condition",
    "Next validation",
    "Evidence",
]
STATUS_MARKERS = (
    "PUBLIC SAMPLE DATA",
    "SYNTHETIC DEMO DATA",
    "VERIFY BEFORE CLAIM",
)
UNQUALIFIED_OUTCOME = re.compile(
    r"(?:\b(?:achieved|increased|improved|reduced|generated|reached|delivered)\b[^\n]{0,80}\b\d+(?:\.\d+)?%|\b\d+(?:\.\d+)?%\s+(?:lift|retention|conversion|growth)|\b(?:winner|retention rate|conversion rate|user growth|revenue)\s*(?:=|was|is)\s*\d)",
    re.I,
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("docs/product-decision-readouts.md"))
    parser.add_argument("--output", type=Path, default=Path("output/product_decision_readouts_report.md"))
    args = parser.parse_args()
    errors: list[str] = []
    try:
        text = args.input.read_text(encoding="utf-8")
    except OSError as exc:
        text = ""
        errors.append(f"input error: {exc}")

    sections = re.findall(r"^## Readout (\d{2}):", text, flags=re.M)
    if sections != EXPECTED_IDS:
        errors.append(f"expected readout ids {EXPECTED_IDS}, found {sections}")
    for marker in STATUS_MARKERS:
        if marker not in text:
            errors.append(f"missing status marker: {marker}")
    if not re.search(r"do\s*>?\s*not\s*>?\s*describe\s*>?\s*a\s*>?\s*shipped\s*>?\s*feature", text, re.I):
        errors.append("missing no-outcome boundary")
    for label in REQUIRED_LABELS:
        count = len(re.findall(rf"\*\*{re.escape(label)} /", text))
        if count < 6:
            errors.append(f"{label}: expected at least 6 bilingual sections, found {count}")
    unsafe = UNQUALIFIED_OUTCOME.findall(text)
    if unsafe:
        errors.append("possible unqualified outcome language: " + " | ".join(unsafe[:3]))

    lines = [
        "# Product Decision Readouts Report",
        "",
        "> OFFLINE STRUCTURE CHECK. This validator checks interview framing and data boundaries; it does not validate user outcomes.",
        "",
        f"- Readouts found: {len(sections)}",
        f"- Validation errors: {len(errors)}",
        "- Data boundary: PUBLIC SAMPLE DATA / SYNTHETIC DEMO DATA / VERIFY BEFORE CLAIM",
        "",
        "| Check | Status |",
        "| --- | --- |",
        f"| Six ordered readouts | {'PASS' if sections == EXPECTED_IDS else 'FAIL'} |",
        f"| Bilingual decision fields | {'PASS' if all(len(re.findall(rf'\\*\\*{re.escape(label)} /', text)) >= 6 for label in REQUIRED_LABELS) else 'FAIL'} |",
        f"| No unqualified outcomes | {'PASS' if not any('possible unqualified outcome language' in error for error in errors) else 'FAIL'} |",
        f"| Overall | {'PASS' if not errors else 'FAIL'} |",
    ]
    if errors:
        lines += ["", "## Errors", ""]
        lines.extend(f"- {error}" for error in errors)
    else:
        lines += ["", "All six readouts include the full problem-to-validation spine and keep outcome claims blocked until verified evidence exists."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {args.output}: readouts={len(sections)} errors={len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
