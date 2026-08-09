# SQL Submission Protocol

The repository intentionally contains only a small reference-answer set. The
remaining questions are practice work for the candidate, not work to be
claimed as completed by the tool.

```powershell
py -3 scripts/coverage_report.py
py -3 scripts/check_answer.py --candidate drills/answers/q01.sql --reference drills/reference/q01.sql
```

`output/drill_coverage.md` records which question numbers have candidate and
reference files without copying reference SQL into the report. For a resume
claim, keep the candidate query, result-set check, data source, schema version,
and a short Observation -> Insight -> Decision note together.
