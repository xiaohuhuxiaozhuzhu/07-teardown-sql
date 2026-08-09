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
