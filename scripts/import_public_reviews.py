"""Normalize a user-provided public review export without making a network request."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


ANALYSIS_FIELDS = ("review_id", "user_id", "created_at", "rating", "source", "theme", "review_text", "active_week_2")
RAW_FIELDS = ("review_id", "created_at", "rating", "review_text")


def main() -> None:
    parser = argparse.ArgumentParser(description="Import a consented/public review CSV locally")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("data/normalized/public_reviews.csv"))
    parser.add_argument("--source", required=True, choices=("app_store_public_export", "google_play_public_export", "public_sample"))
    args = parser.parse_args()
    rows = list(csv.DictReader(args.input.open(encoding="utf-8", newline="")))
    input_fields = set(rows[0]) if rows else set()
    missing_raw = [field for field in RAW_FIELDS if field not in input_fields]
    if missing_raw:
        raise SystemExit("missing minimum public-review columns: " + ", ".join(missing_raw))
    analysis_ready = set(ANALYSIS_FIELDS).issubset(input_fields)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(ANALYSIS_FIELDS) + ["import_source", "normalization_status", "data_status"])
        writer.writeheader()
        for index, row in enumerate(rows, start=1):
            if analysis_ready:
                normalized = {field: row[field] for field in ANALYSIS_FIELDS}
                status = "ANALYSIS_SCHEMA_READY"
            else:
                normalized = {
                    "review_id": row["review_id"],
                    "user_id": f"anonymous_public_row_{index}",
                    "created_at": row["created_at"],
                    "rating": row["rating"],
                    "source": args.source,
                    "theme": "unclassified",
                    "review_text": row["review_text"],
                    "active_week_2": "TODO: unavailable in public review export",
                }
                status = "RAW_IMPORT_REVIEW_REQUIRED"
            writer.writerow({**normalized, "import_source": args.source, "normalization_status": status, "data_status": "PUBLIC SAMPLE DATA / HUMAN LICENSE CHECK REQUIRED"})
    print(f"normalized {len(rows)} rows from {args.source}; schema_status={'analysis' if analysis_ready else 'raw review required'}; no network request made")


if __name__ == "__main__":
    main()
