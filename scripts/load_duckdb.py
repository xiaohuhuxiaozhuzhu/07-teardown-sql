"""Load public sample reviews/events into DuckDB when the optional package is installed."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--reviews", type=Path, default=Path("data/sample/reviews.csv")); parser.add_argument("--events", type=Path, default=Path("data/sample/events.csv")); parser.add_argument("--database", type=Path, default=Path("data/portfolio.duckdb")); parser.add_argument("--dry-run", action="store_true"); args = parser.parse_args()
    review_count = sum(1 for _ in csv.DictReader(args.reviews.open(encoding="utf-8", newline=""))); event_count = sum(1 for _ in csv.DictReader(args.events.open(encoding="utf-8", newline=""))) if args.events.exists() else 0
    changelog_path = args.reviews.parent / "changelog.csv"; experiment_path = args.reviews.parent / "experiment_events.csv"
    changelog_count = sum(1 for _ in csv.DictReader(changelog_path.open(encoding="utf-8", newline=""))) if changelog_path.exists() else 0
    experiment_count = sum(1 for _ in csv.DictReader(experiment_path.open(encoding="utf-8", newline=""))) if experiment_path.exists() else 0
    if args.dry_run:
        print(f"dry-run: reviews={review_count}, events={event_count}, changelog={changelog_count}, experiment_events={experiment_count}, database={args.database}"); print("plan: CREATE reviews/events/changelog/experiment_events from CSV; source_status=PUBLIC SAMPLE DATA"); return
    try:
        import duckdb
    except ImportError as exc:
        raise SystemExit("DuckDB is not installed. Run `py -3 -m pip install duckdb` in an isolated environment, or use --dry-run.") from exc
    args.database.parent.mkdir(parents=True, exist_ok=True); conn = duckdb.connect(str(args.database)); conn.execute("CREATE OR REPLACE TABLE reviews AS SELECT * FROM read_csv_auto(?)", [str(args.reviews)]); conn.execute("CREATE OR REPLACE TABLE events AS SELECT * FROM read_csv_auto(?)", [str(args.events)]);
    if changelog_path.exists(): conn.execute("CREATE OR REPLACE TABLE changelog AS SELECT * FROM read_csv_auto(?)", [str(changelog_path)])
    if experiment_path.exists(): conn.execute("CREATE OR REPLACE TABLE experiment_events AS SELECT * FROM read_csv_auto(?)", [str(experiment_path)])
    conn.close(); print(f"loaded reviews={review_count}, events={event_count}, changelog={changelog_count}, experiment_events={experiment_count} into {args.database}")


if __name__ == "__main__":
    main()
