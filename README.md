# 07 - AI Product Teardown + SQL

A product-manager practice repository combining public sample review analysis, SQLite/DuckDB-compatible SQL drills, product teardown, prioritization, PRD, instrumentation, and experiment design.

Product conclusions are labeled as observations or hypotheses until validated with real users and instrumented events.

The SQL design is portable to [DuckDB](https://github.com/duckdb/duckdb), but the local command uses SQLite so an interviewer can run it without installing a database server.

Mother-product link: the teardown uses AI Research Digest as the product case and turns evidence friction into testable PRD and instrumentation hypotheses.

Additional practice evidence: `drills/questions.md`, `docs/three_prds.md`, `docs/instrumentation.md`, and `docs/prototype.html`.
User research and experiment contracts: `docs/user_research_kit.md`, `docs/strategy_map.md`, `docs/experiment_design.md`, and `data/sample/usage_diary_template.csv`.
PM case pack: `data/sample/pm_case_pack.json`, `docs/sql-pm-case-pack.md`, and `output/pm_case_pack_report.md`.
Product decision readouts: `docs/product-decision-readouts.md`, `scripts/validate_product_decision_readouts.py`, and `output/product_decision_readouts_report.md` turn all six cases into a consistent interview readout with trade-offs, metric contracts, guardrails, instrumentation, failure conditions, and next validation.
SQL practice log: `data/sample/sql_practice_log.csv`, `docs/sql-practice-log.md`, and `output/sql_practice_log_report.md`.
SQL practice cockpit: `app/sql_practice_cockpit.html`, `scripts/render_sql_practice_cockpit.py`, `scripts/validate_sql_practice_cockpit.py`, and `output/sql_practice_cockpit_report.md`.
14-day usage diary workspace: `app/usage_diary_workspace.html`, `scripts/render_usage_diary_workspace.py`, `scripts/validate_usage_diary_workspace.py`, and `output/usage_diary_workspace_report.md` provide a local-only interface for the existing 14-day task template.
SQL-to-PRD case review workspace: `app/pm_case_review_workspace.html`, `scripts/render_pm_case_review_workspace.py`, `scripts/validate_pm_case_review_workspace.py`, and `output/pm_case_review_workspace_report.md` provide six browser-local case cards. Formal case-pack fields stay read-only; personal SQL, checker notes, product reasoning, trade-offs, evidence location, and next validation remain candidate-owned.
PM evidence readiness: `scripts/render_pm_evidence_readiness.py`, `docs/pm-evidence-readiness.md`, and `output/pm_evidence_readiness.md` connect the six case narratives to the SQL practice log and 14-day diary, keeping personal-answer and usage gates explicit.

Product case study: `docs/case-study.md`.

## Run

```powershell
py -3 scripts/run_queries.py --input data/sample/reviews.csv --output output/teardown_metrics.md
py -3 scripts/load_duckdb.py --dry-run
py -3 scripts/check_answer.py --candidate drills/answers/q01.sql --reference drills/reference/q01.sql
py -3 scripts/check_answer.py --candidate drills/answers/q31.sql --reference drills/reference/q31.sql
py -3 scripts/check_answer.py --candidate drills/answers/q34.sql --reference drills/reference/q34.sql
py -3 scripts/check_answer.py --candidate drills/answers/q39.sql --reference drills/reference/q39.sql
py -3 scripts/import_public_reviews.py --input data/sample/reviews.csv --source public_sample --output data/normalized/public_reviews.csv
py -3 scripts/coverage_report.py --output output/drill_coverage.md
py -3 scripts/experiment_readiness.py --input data/sample/experiment_events.csv --output output/experiment_readiness.md
py -3 scripts/validate_pm_case_pack.py --input data/sample/pm_case_pack.json --output output/pm_case_pack_report.md
py -3 scripts/render_pm_case_review_workspace.py --input data/sample/pm_case_pack.json --output app/pm_case_review_workspace.html
py -3 scripts/validate_pm_case_review_workspace.py --html app/pm_case_review_workspace.html --input data/sample/pm_case_pack.json --output output/pm_case_review_workspace_report.md
py -3 scripts/create_sql_practice_log.py --questions drills/questions.md --answers drills/answers --output data/sample/sql_practice_log.csv
py -3 scripts/validate_sql_practice_log.py --questions drills/questions.md --log data/sample/sql_practice_log.csv --output output/sql_practice_log_report.md
py -3 scripts/render_sql_practice_cockpit.py --questions drills/questions.md --log data/sample/sql_practice_log.csv --output output/sql_practice_cockpit.html
py -3 scripts/validate_sql_practice_cockpit.py --log data/sample/sql_practice_log.csv --html output/sql_practice_cockpit.html --output output/sql_practice_cockpit_report.md
py -3 scripts/render_usage_diary_workspace.py --input data/sample/usage_diary_template.csv --output app/usage_diary_workspace.html
py -3 scripts/validate_usage_diary_workspace.py --html app/usage_diary_workspace.html --input data/sample/usage_diary_template.csv --output output/usage_diary_workspace_report.md
```

`docs/sql_submission_protocol.md` and `output/drill_coverage.md` keep the candidate's independent SQL practice separate from the small reference-answer set.
`output/experiment_readiness.md` applies the sample-size and guardrail contract before any variant is described as a winner.
`docs/sql-pm-case-pack.md` turns six SQL observations into separate hypotheses, decisions, metric contracts, and evidence links; the cases remain synthetic/public-sample practice until the candidate adds verified evidence.
`docs/product-decision-readouts.md` is the presentation layer for those six cases. It keeps the problem-to-decision chain explicit and labels every conclusion as public sample or synthetic demo data until a dated, source-linked, human-reviewed artifact exists.
`docs/sql-practice-log.md` keeps independent SQL practice separate from reference answers and requires a personal observation/decision before a row can be marked `CHECKED`.
`output/sql_practice_cockpit.html` is a static, local-first practice surface. It can save drafts in browser storage and download a candidate SQL file, but it does not load reference SQL or change the practice log. Use the existing checker from PowerShell after downloading a candidate file.
`app/usage_diary_workspace.html` keeps the 14 daily tasks and formal statuses read-only while saving observation drafts in browser storage. It cannot mark usage complete, infer retention, or update a resume.
