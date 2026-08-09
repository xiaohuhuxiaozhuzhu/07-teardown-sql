# Analysis Schema

Status: `PUBLIC SAMPLE DATA` and SQLite/DuckDB-compatible.

| Table | Purpose | Important fields |
| --- | --- | --- |
| `reviews` | Product feedback fixture | `review_id`, `user_id`, `created_at`, `rating`, `theme`, `review_text`, `active_week_2` |
| `events` | Funnel and cohort fixture | `event_id`, `user_id`, `event_name`, `event_at`, `source`, `variant` |
| `changelog` | Optional public release-note import | `product`, `released_at`, `version`, `change_type`, `module`, `source_url` |
| `experiment_events` | Synthetic variant exposure/conversion fixture | `user_id`, `variant`, `event_name`, `event_at`, `data_status` |

Run `py -3 scripts/load_duckdb.py --dry-run` to inspect the import plan without creating a database. The real loader requires the optional DuckDB package and never downloads private data.
