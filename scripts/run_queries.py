"""Run product teardown SQL against public sample review fixtures."""
from __future__ import annotations

import argparse
import csv
import sqlite3
from pathlib import Path


QUERIES = {
    "theme_summary": """
        SELECT theme, COUNT(*) AS reviews, ROUND(AVG(rating), 2) AS avg_rating,
               ROUND(AVG(active_week_2), 2) AS week_2_active_proxy
        FROM reviews GROUP BY theme ORDER BY avg_rating ASC
    """,
    "negative_share": """
        SELECT theme, COUNT(*) AS negative_reviews
        FROM reviews WHERE rating <= 2 GROUP BY theme ORDER BY negative_reviews DESC
    """,
    "weekly_signal": """
        SELECT substr(created_at, 1, 7) AS month, COUNT(*) AS reviews,
               ROUND(AVG(rating), 2) AS avg_rating, ROUND(AVG(active_week_2), 2) AS active_proxy
        FROM reviews GROUP BY month ORDER BY month
    """,
}


def load(conn: sqlite3.Connection, path: Path) -> None:
    conn.executescript((path.parent / "schema.sql").read_text(encoding="utf-8"))
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    conn.executemany(
        "INSERT INTO reviews VALUES (:review_id, :user_id, :created_at, :rating, :source, :theme, :review_text, :active_week_2)",
        rows,
    )


def table(headers: list[str], rows: list[tuple]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    lines.extend("| " + " | ".join(str(value) for value in row) + " |" for row in rows)
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/sample/reviews.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/teardown_metrics.md"))
    args = parser.parse_args()
    conn = sqlite3.connect(":memory:")
    load(conn, args.input)
    report = ["# SQL teardown metrics", "", "> Dataset: PUBLIC SAMPLE DATA. These are not product KPIs.", ""]
    for name, query in QUERIES.items():
        rows = conn.execute(query).fetchall()
        report += [f"## {name}", ""]
        if name == "theme_summary":
            report += table(["theme", "reviews", "avg_rating", "week_2_active_proxy"], rows)
        elif name == "negative_share":
            report += table(["theme", "negative_reviews"], rows)
        else:
            report += table(["month", "reviews", "avg_rating", "active_proxy"], rows)
        report.append("")
    report += ["## Interpretation", "", "- Observation: trust has the lowest sample rating and the highest concentration of blocking feedback.", "- Observation: workflow feedback mixes weekly return intent with export friction.", "- Hypothesis: showing evidence and limitations earlier could improve trust and week-2 activation.", "- TODO: validate with instrumented events and interviews before treating these as product decisions."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"wrote SQL teardown report to {args.output}")


if __name__ == "__main__":
    main()
