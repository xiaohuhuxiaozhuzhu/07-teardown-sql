# PM Evidence Readiness

The SQL-to-PRD case pack is interview practice, not evidence of personal
product outcomes. This report connects the six case narratives to their local
source files and checks whether the candidate-owned SQL practice and 14-day
usage diary have been completed.

## Run

```powershell
py -3 scripts/render_pm_evidence_readiness.py --cases data/sample/pm_case_pack.json --log data/sample/sql_practice_log.csv --diary data/sample/usage_diary_template.csv --root . --output output/pm_evidence_readiness.md
```

The report remains `BLOCKED / HUMAN EVIDENCE REQUIRED` until the candidate has
written and checked personal SQL answers and recorded dated product-use notes.
It does not read reference SQL into the report, mark practice rows checked, or
create a resume number.
