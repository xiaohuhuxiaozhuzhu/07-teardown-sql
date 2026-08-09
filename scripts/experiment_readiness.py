"""Check whether a synthetic experiment fixture is ready for a product decision."""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


MIN_PLANNING_EXPOSURES = 30


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/sample/experiment_events.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/experiment_readiness.md"))
    args = parser.parse_args()
    with args.input.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    grouped: dict[str, dict[str, set[str]]] = defaultdict(lambda: {"exposure": set(), "export_click": set()})
    for row in rows:
        variant = row.get("variant", "TODO")
        event = row.get("event_name", "")
        if event in grouped[variant]:
            grouped[variant][event].add(row.get("user_id", ""))
    lines = [
        "# Experiment Readiness Gate",
        "",
        "> PUBLIC SAMPLE DATA. This report is a pre-decision check, not an A/B test result or significance claim.",
        "",
        f"- Planning minimum: {MIN_PLANNING_EXPOSURES} eligible exposure users per variant.",
        "- Planned observation period: at least 7 days after a stable release.",
        "- Primary metric: export clicks divided by eligible exposures.",
        "- Guardrails: source-open completion, missing-source flags, task completion time, and reviewer confusion.",
        "",
        "## Variant gate",
        "",
        "| Variant | Exposed users | Export users | Fixture rate | Sample gate | Decision status |",
        "| --- | ---: | ---: | ---: | --- | --- |",
    ]
    for variant in sorted(grouped):
        exposed = grouped[variant]["exposure"]
        converted = grouped[variant]["export_click"]
        rate = len(converted) / len(exposed) if exposed else 0
        enough = len(exposed) >= MIN_PLANNING_EXPOSURES
        gate = "PASS" if enough else "TODO: collect more eligible exposure"
        lines.append(f"| {variant} | {len(exposed)} | {len(converted)} | {rate:.3f} | {gate} | {'READY FOR REVIEW' if enough else 'DO NOT CALL A WINNER'} |")

    lines += [
        "",
        "## Product decision protocol",
        "",
        "1. Freeze the variant definition and event schema before looking at results.",
        "2. Confirm that each user has one exposure and that the observation window is complete.",
        "3. Review guardrails and qualitative notes alongside the primary metric.",
        "4. Only after the planning gate passes, run a formal power analysis and choose a confidence method.",
        "5. If the gate fails, record the learning as a hypothesis and do not update the resume with a lift number.",
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote experiment readiness: variants={len(grouped)}")


if __name__ == "__main__":
    main()
