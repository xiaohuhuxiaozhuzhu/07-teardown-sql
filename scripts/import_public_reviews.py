"""Normalize a user-provided public review export without making a network request."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


FIELDS = ("review_id", "user_id", "created_at", "rating", "source", "theme", "review_text", "active_week_2")


def main() -> None:
    parser = argparse.ArgumentParser(description="Import a consented/public review CSV locally")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("data/normalized/public_reviews.csv"))
    parser.add_argument("--source", required=True, choices=("app_store_public_export", "google_play_public_export", "public_sample"))
    args = parser.parse_args()
    rows = list(csv.DictReader(args.input.open(encoding="utf-8", newline="")))
    missing = [field for field in FIELDS if field not in (rows[0] if rows else {})]
    if missing:
        raise SystemExit("missing required columns: " + ", ".join(missing))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(FIELDS) + ["import_source", "data_status"])
        writer.writeheader()
        for row in rows:
            if any(field not in row for field in FIELDS):
                raise SystemExit("row has an incomplete schema")
            writer.writerow({**{field: row[field] for field in FIELDS}, "import_source": args.source, "data_status": "PUBLIC SAMPLE DATA / HUMAN LICENSE CHECK REQUIRED"})
    print(f"normalized {len(rows)} rows from {args.source}; no network request made")


if __name__ == "__main__":
    main()
