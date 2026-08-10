# 14-Day Usage Diary Workspace

`app/usage_diary_workspace.html` is a local preparation surface for
`data/sample/usage_diary_template.csv`. The fourteen task prompts remain
read-only; the candidate records a date, observation, friction, evidence,
workaround, hypothesis, decision note, evidence location, and stop reason in
the browser.

## Run

```powershell
py -3 scripts/render_usage_diary_workspace.py --input data/sample/usage_diary_template.csv --output app/usage_diary_workspace.html
py -3 scripts/validate_usage_diary_workspace.py --html app/usage_diary_workspace.html --input data/sample/usage_diary_template.csv --output output/usage_diary_workspace_report.md
```

Save and export use browser `localStorage` only. Keep the diary free of names,
emails, account identifiers, private messages, personal screenshots, and
employer-confidential notes. `decision_status` and `data_status` are rendered
as read-only context; the workspace cannot change the CSV, mark a day complete,
infer retention/conversion, or update a resume.

After personally using the target product for fourteen days, a human reviewer
can copy verified rows into a separate evidence artifact and run the project
validators. A missing permission or unverifiable observation should remain a
stop reason rather than a fabricated entry.
