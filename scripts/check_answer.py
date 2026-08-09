"""Compare a candidate SQL result with a reference result without revealing the SQL answer."""
from __future__ import annotations

import argparse
import csv
import sqlite3
from pathlib import Path


def load(conn: sqlite3.Connection, reviews: Path, events: Path | None) -> None:
    conn.executescript((reviews.parent / "schema.sql").read_text(encoding="utf-8"))
    with reviews.open(encoding="utf-8", newline="") as handle:
        conn.executemany("INSERT INTO reviews VALUES (:review_id, :user_id, :created_at, :rating, :source, :theme, :review_text, :active_week_2)", csv.DictReader(handle))
    if events and events.exists():
        with events.open(encoding="utf-8", newline="") as handle:
            conn.executemany("INSERT INTO events VALUES (:event_id, :user_id, :event_name, :event_at, :source, :variant)", csv.DictReader(handle))
    changelog = reviews.parent / "changelog.csv"
    if changelog.exists():
        with changelog.open(encoding="utf-8", newline="") as handle:
            conn.executemany("INSERT INTO changelog VALUES (:change_id, :product, :released_at, :version, :change_type, :module, :source_url, :data_status)", csv.DictReader(handle))
    experiment_events = reviews.parent / "experiment_events.csv"
    if experiment_events.exists():
        with experiment_events.open(encoding="utf-8", newline="") as handle:
            conn.executemany("INSERT INTO experiment_events VALUES (:event_id, :user_id, :variant, :event_name, :event_at, :data_status)", csv.DictReader(handle))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--reviews", type=Path, default=Path("data/sample/reviews.csv"))
    parser.add_argument("--events", type=Path, default=Path("data/sample/events.csv"))
    args = parser.parse_args()
    conn = sqlite3.connect(":memory:"); load(conn, args.reviews, args.events)
    candidate = conn.execute(args.candidate.read_text(encoding="utf-8")).fetchall(); reference = conn.execute(args.reference.read_text(encoding="utf-8")).fetchall()
    candidate_norm = sorted(tuple(str(value) for value in row) for row in candidate); reference_norm = sorted(tuple(str(value) for value in row) for row in reference)
    if candidate_norm == reference_norm:
        print("PASS: result set matches the reference."); return
    print(f"FAIL: result set differs; candidate_rows={len(candidate_norm)}, reference_rows={len(reference_norm)}")
    print(f"Rows only in candidate: {len(set(candidate_norm) - set(reference_norm))}")
    print(f"Rows only in reference: {len(set(reference_norm) - set(candidate_norm))}")
    raise SystemExit(1)


if __name__ == "__main__":
    main()
