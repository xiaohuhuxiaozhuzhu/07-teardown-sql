# SQL Practice Log

`data/sample/sql_practice_log.csv` tracks all 40 SQL questions without copying
reference SQL into the candidate workflow. The generator marks the four
existing sample answer files as `PERSONAL_REWRITE_REQUIRED`; they are not
treated as independent work.

Create or refresh the metadata log:

```powershell
py -3 scripts/create_sql_practice_log.py --questions drills/questions.md --answers drills/answers --output data/sample/sql_practice_log.csv
```

Validate it before a practice review:

```powershell
py -3 scripts/validate_sql_practice_log.py --questions drills/questions.md --log data/sample/sql_practice_log.csv --output output/sql_practice_log_report.md
```

Only the candidate may change a row to `CHECKED`. That state requires an answer
path, dated attempt, 1–5 self-confidence, an Observation, and a product Decision.
The log is a practice aid and cannot prove SQL skill or a shipped product result.
