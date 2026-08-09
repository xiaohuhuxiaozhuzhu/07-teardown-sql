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
    "funnel": """
        SELECT event_name, COUNT(DISTINCT user_id) AS users
        FROM events WHERE event_name IN ('signup', 'digest_open', 'source_open', 'digest_saved')
        GROUP BY event_name ORDER BY CASE event_name WHEN 'signup' THEN 1 WHEN 'digest_open' THEN 2 WHEN 'source_open' THEN 3 ELSE 4 END
    """,
    "cohort_retention": """
        WITH signups AS (SELECT user_id, substr(event_at, 1, 7) AS cohort_month FROM events WHERE event_name = 'signup'), active AS (SELECT DISTINCT user_id FROM events WHERE event_name = 'digest_open')
        SELECT cohort_month, COUNT(*) AS signups, COUNT(active.user_id) AS active_users, ROUND(CAST(COUNT(active.user_id) AS REAL) / COUNT(*), 3) AS active_rate
        FROM signups LEFT JOIN active USING (user_id) GROUP BY cohort_month ORDER BY cohort_month
    """,
    "variant_conversion": """
        SELECT variant, COUNT(DISTINCT CASE WHEN event_name = 'exposure' THEN user_id END) AS exposed_users,
               COUNT(DISTINCT CASE WHEN event_name = 'export_click' THEN user_id END) AS converted_users,
               ROUND(CAST(COUNT(DISTINCT CASE WHEN event_name = 'export_click' THEN user_id END) AS REAL) /
                     NULLIF(COUNT(DISTINCT CASE WHEN event_name = 'exposure' THEN user_id END), 0), 3) AS conversion_rate
        FROM experiment_events GROUP BY variant ORDER BY variant
    """,
    "changelog_timeline": """
        SELECT product, strftime('%Y-%m', released_at) AS release_month, version, change_type, module
        FROM changelog ORDER BY released_at, version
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
    events_path = path.parent / "events.csv"
    if events_path.exists():
        with events_path.open(encoding="utf-8", newline="") as handle:
            conn.executemany("INSERT INTO events VALUES (:event_id, :user_id, :event_name, :event_at, :source, :variant)", csv.DictReader(handle))
    changelog_path = path.parent / "changelog.csv"
    if changelog_path.exists():
        with changelog_path.open(encoding="utf-8", newline="") as handle:
            conn.executemany("INSERT INTO changelog VALUES (:change_id, :product, :released_at, :version, :change_type, :module, :source_url, :data_status)", csv.DictReader(handle))
    experiment_path = path.parent / "experiment_events.csv"
    if experiment_path.exists():
        with experiment_path.open(encoding="utf-8", newline="") as handle:
            conn.executemany("INSERT INTO experiment_events VALUES (:event_id, :user_id, :variant, :event_name, :event_at, :data_status)", csv.DictReader(handle))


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
        elif name == "funnel":
            report += table(["event_name", "users"], rows)
        elif name == "cohort_retention":
            report += table(["cohort_month", "signups", "active_users", "active_rate"], rows)
        elif name == "variant_conversion":
            report += table(["variant", "exposed_users", "converted_users", "conversion_rate"], rows)
        elif name == "changelog_timeline":
            report += table(["product", "release_month", "version", "change_type", "module"], rows)
        else:
            report += table(["month", "reviews", "avg_rating", "active_proxy"], rows)
        report.append("")
    report += ["## Interpretation", "", "- Observation: trust has the lowest sample rating and the highest concentration of blocking feedback.", "- Observation: workflow feedback mixes weekly return intent with export friction.", "- Hypothesis: showing evidence and limitations earlier could improve trust and week-2 activation.", "- TODO: validate with instrumented events and interviews before treating these as product decisions."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"wrote SQL teardown report to {args.output}")


if __name__ == "__main__":
    main()
