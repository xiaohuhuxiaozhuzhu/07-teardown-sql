# SQL To Product Manager Case Pack

This pack makes the SQL project interviewable as product work. Each case
separates `Observation`, `Hypothesis`, and `Decision`, then names the metric
contract and local evidence path.

The structured source is `data/sample/pm_case_pack.json`. Validate it with:

```powershell
py -3 scripts/validate_pm_case_pack.py --input data/sample/pm_case_pack.json --output output/pm_case_pack_report.md
```

All entries use `PUBLIC SAMPLE DATA / VERIFY BEFORE CLAIM`. They do not claim a
shipped feature, user result, retention lift, or experiment winner.

For candidate-owned practice, render `app/pm_case_review_workspace.html` with
`py -3 scripts/render_pm_case_review_workspace.py`. The six cards expose the
formal case only as read-only context and save personal SQL attempts, checker
notes, Observation/Hypothesis/Decision rewrites, metric contracts, trade-offs,
evidence locations, and next validations in browser-local storage. The page
does not load answer keys or update `sql_practice_log.csv`.
