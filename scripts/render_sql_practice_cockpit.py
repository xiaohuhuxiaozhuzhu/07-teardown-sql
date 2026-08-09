"""Render a local SQL practice cockpit without exposing reference SQL."""
from __future__ import annotations

import argparse
import csv
import html
import json
from pathlib import Path


def load_rows(questions_path: Path, log_path: Path) -> list[dict[str, str]]:
    questions: dict[str, str] = {}
    for line in questions_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if ". " not in line or not line[:1].isdigit():
            continue
        number, prompt = line.split(". ", 1)
        questions[f"Q{int(number):02d}"] = prompt
    with log_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["prompt"] = questions.get(row["question_id"], row.get("prompt", ""))
    return rows


def card(row: dict[str, str]) -> str:
    qid = html.escape(row["question_id"], quote=True)
    category = html.escape(row.get("category", "uncategorized"), quote=True)
    prompt = html.escape(row.get("prompt", ""), quote=True)
    status = html.escape(row.get("attempt_status", "TODO"), quote=True)
    answer_path = html.escape(row.get("answer_path", "TODO"), quote=True)
    checker = f"py -3 scripts/check_answer.py --candidate <your-file> --reference drills/reference/{row['question_id'].lower()}.sql"
    return f'''<article class="question-card" data-id="{qid}" data-category="{category}" data-status="{status}">
<div class="card-head"><strong>{qid}</strong><span>{category}</span><span class="status">{status}</span></div>
<h2>{prompt}</h2><p class="boundary">PUBLIC SAMPLE DATA / PERSONAL PRACTICE REQUIRED</p>
<label>Your SQL answer<textarea id="sql-{qid}" class="sql" spellcheck="false" placeholder="Write your own query. Reference SQL is never loaded."></textarea></label>
<div class="two"><label>Confidence (1-5)<input id="confidence-{qid}" type="number" min="1" max="5"></label><label>Attempt date<input id="date-{qid}" type="date"></label></div>
<label>Observation<textarea id="observation-{qid}" placeholder="What did the result show?"></textarea></label>
<label>Product decision<textarea id="decision-{qid}" placeholder="What would you test or change next?"></textarea></label>
<div class="actions"><button data-action="save" data-id="{qid}">Save draft</button><button data-action="download" data-id="{qid}">Download SQL</button><button data-action="copy" data-id="{qid}">Copy checker</button></div>
<details><summary>Submission boundary</summary><p>Existing answer path: <code>{answer_path}</code>. Save a candidate file locally before running:</p><code>{html.escape(checker, quote=True)}</code></details>
<p class="saved" id="saved-{qid}" aria-live="polite"></p></article>'''


def render(rows: list[dict[str, str]]) -> str:
    cards = "\n".join(card(row) for row in rows)
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SQL Practice Cockpit | AI Product Teardown</title><style>
:root{{--ink:#17202a;--muted:#64727f;--line:#d7dee5;--paper:#f7f8fa;--accent:#0f766e;--warn:#8a4b08}}*{{box-sizing:border-box}}body{{margin:0;color:var(--ink);background:var(--paper);font:15px/1.5 system-ui,sans-serif}}header{{padding:28px 5vw 22px;background:#fff;border-bottom:1px solid var(--line)}}h1{{margin:0;font-size:clamp(26px,4vw,42px);line-height:1.12}}.eyebrow{{margin:0 0 5px;color:var(--accent);font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}}.lede{{max-width:760px;color:var(--muted)}}.boundary{{padding:8px 10px;color:var(--warn);background:#fff4e5;border-left:3px solid #d9912b;font-size:12px;font-weight:700}}.toolbar{{position:sticky;top:0;z-index:2;display:flex;gap:10px;flex-wrap:wrap;padding:14px 5vw;background:#f7f8faf5;border-bottom:1px solid var(--line)}}.toolbar input{{flex:1 1 260px}}.toolbar select{{flex:0 1 200px}}input,select,textarea,button{{font:inherit}}input,select,textarea{{width:100%;border:1px solid var(--line);border-radius:5px;background:#fff;padding:9px 10px;color:var(--ink)}}main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:16px;padding:24px 5vw 70px}}.question-card{{display:flex;flex-direction:column;gap:8px;padding:18px;background:#fff;border:1px solid var(--line);border-radius:7px}}.question-card[hidden]{{display:none}}.card-head{{display:flex;gap:8px;align-items:center;color:var(--muted);font-size:12px}}.card-head strong{{color:var(--accent)}}.status{{margin-left:auto;padding:3px 7px;border:1px solid var(--line);border-radius:999px;color:var(--warn);background:#fff9f0}}h2{{margin:2px 0 4px;font-size:18px;line-height:1.3}}label{{color:var(--muted);font-size:12px;font-weight:700}}textarea{{resize:vertical;min-height:62px}}textarea.sql{{min-height:126px;font:13px/1.45 ui-monospace,monospace}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.two label{{display:flex;flex-direction:column;gap:5px}}.actions{{display:flex;flex-wrap:wrap;gap:8px}}button{{border:1px solid var(--accent);border-radius:5px;padding:8px 10px;background:var(--accent);color:#fff;cursor:pointer}}button+button{{background:#fff;color:var(--accent)}}details{{color:var(--muted);font-size:12px}}summary{{cursor:pointer;font-weight:700}}code{{overflow-wrap:anywhere}}.saved{{min-height:18px;margin:0;color:var(--accent);font-size:12px}}@media(max-width:560px){{.two{{grid-template-columns:1fr}}.actions button{{flex:1 1 100%}}}}
</style></head><body><header><p class="eyebrow">AI Product Teardown / PM Practice</p><h1>SQL Practice Cockpit</h1><p class="lede">A local, candidate-owned workspace for 40 product analytics drills. Drafts stay in this browser until downloaded. Reference SQL is intentionally excluded.</p><p class="boundary">OFFLINE PRACTICE CONTRACT: no production metrics, user outcomes, or resume claims are inferred from this fixture.</p></header>
<section class="toolbar"><input id="search" type="search" placeholder="Search question or category"><select id="status-filter"><option value="all">All statuses</option><option>TODO</option><option>PERSONAL_REWRITE_REQUIRED</option><option>PERSONAL_DRAFT</option><option>CHECKED</option><option>BLOCKED</option></select><span id="count"></span></section><main id="questions">{cards}</main>
<script>const INITIAL_ROWS={data};const names=['sql','confidence','date','observation','decision'];const key=id=>`sql-cockpit:${{id}}`;function els(id){{return names.map(n=>document.getElementById(`${{n}}-${{id}}`))}}function load(id){{const raw=localStorage.getItem(key(id));if(!raw)return;try{{const d=JSON.parse(raw);els(id).forEach((e,i)=>{{if(e&&d[names[i]]!==undefined)e.value=d[names[i]]}})}}catch{{}}}}function save(id){{const d={{}};els(id).forEach((e,i)=>d[names[i]]=e.value);localStorage.setItem(key(id),JSON.stringify(d));document.getElementById(`saved-${{id}}`).textContent='Draft saved locally; status remains candidate-owned.'}}function download(name,body){{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([body],{{type:'text/plain'}}));a.download=name;a.click()}}function act(action,id){{if(action==='save')save(id);if(action==='download'){{const sql=document.getElementById(`sql-${{id}}`).value;if(sql.trim())download(`${{id.toLowerCase()}}.sql`,sql+'\\n');else document.getElementById(`saved-${{id}}`).textContent='Write a candidate query before downloading.'}}if(action==='copy'){{const c=`py -3 scripts/check_answer.py --candidate <your-file> --reference drills/reference/${{id.toLowerCase()}}.sql`;navigator.clipboard?.writeText(c);document.getElementById(`saved-${{id}}`).textContent='Checker command copied when browser permission is available.'}}}}function filter(){{const q=document.getElementById('search').value.toLowerCase(),s=document.getElementById('status-filter').value;let n=0;document.querySelectorAll('.question-card').forEach(c=>{{const show=(c.textContent+' '+c.dataset.category).toLowerCase().includes(q)&&(s==='all'||c.dataset.status===s);c.hidden=!show;if(show)n++}});document.getElementById('count').textContent=`${{n}} / ${{INITIAL_ROWS.length}} questions shown`}}document.querySelectorAll('.question-card').forEach(c=>{{const id=c.dataset.id;load(id);c.querySelectorAll('button').forEach(b=>b.onclick=()=>act(b.dataset.action,id))}});search.oninput=filter;document.getElementById('status-filter').onchange=filter;filter();</script></body></html>'''


def main() -> int:
    parser = argparse.ArgumentParser(description="Render the SQL practice cockpit")
    parser.add_argument("--questions", type=Path, default=Path("drills/questions.md"))
    parser.add_argument("--log", type=Path, default=Path("data/sample/sql_practice_log.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/sql_practice_cockpit.html"))
    args = parser.parse_args()
    rows = load_rows(args.questions, args.log)
    if len(rows) != 40:
        raise SystemExit(f"expected 40 practice rows, found {len(rows)}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(rows), encoding="utf-8")
    print(f"wrote {args.output}: questions={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
