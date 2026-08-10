"""Render a local-only 14-day product usage diary workspace."""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
from pathlib import Path


LOCAL_FIELDS = (
    "date",
    "task_note",
    "friction_note",
    "evidence_found",
    "workaround",
    "product_hypothesis",
    "decision_note",
    "evidence_location",
    "stop_reason",
)
SECRET_PATTERN = re.compile(
    r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)",
    re.I,
)


def esc(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def control(field: str, day: str) -> str:
    labels = {
        "date": "observed date",
        "task_note": "task note",
        "friction_note": "friction observed",
        "evidence_found": "evidence found",
        "workaround": "workaround",
        "product_hypothesis": "product hypothesis",
        "decision_note": "decision note",
        "evidence_location": "evidence location",
        "stop_reason": "stop reason",
    }
    placeholders = {
        "date": "YYYY-MM-DD; leave TODO until you actually use the product",
        "task_note": "What you tried, without private account data",
        "friction_note": "Observable friction, error, or uncertainty",
        "evidence_found": "What public/source-linked evidence did you find?",
        "workaround": "What did you do instead, or NOT OBSERVED",
        "product_hypothesis": "A testable product hypothesis, not a result",
        "decision_note": "What would you keep, change, or test next?",
        "evidence_location": "Local artifact path or anonymized note ID",
        "stop_reason": "Why the day remains TODO or must stop",
    }
    tag = "input" if field == "date" else "textarea"
    attrs = ' type="text"' if tag == "input" else ""
    cls = "" if field in {"date", "task_note"} else "wide"
    return f'<label class="{cls}">{esc(labels[field])}<{tag}{attrs} data-field="{esc(field)}" data-day="{esc(day)}" placeholder="{esc(placeholders[field])}"></{tag}></label>'


def card(row: dict[str, str]) -> str:
    day = row.get("day", "")
    fields = "".join(control(field, day) for field in LOCAL_FIELDS)
    return f'''<article class="day-card" data-day="{esc(day)}"><header><span class="eyebrow">DAY {esc(day)}</span><span class="badge">{esc(row.get("data_status"))}</span><h2>{esc(row.get("task"))}</h2></header><p class="formal">Formal decision_status: {esc(row.get("decision_status"))} · data_status: {esc(row.get("data_status"))}</p><p class="notice-small">LOCAL DRAFT ONLY / REAL 14-DAY USE REQUIRED. Keep this diary free of names, emails, account identifiers, private messages, screenshots with personal data, and employer-confidential information.</p><section class="fields"><h3>Local observation handoff</h3>{fields}</section><button type="button" data-save="{esc(day)}">Save local day</button><span class="saved" data-saved="{esc(day)}"></span></article>'''


def render(rows: list[dict[str, str]]) -> str:
    cards = "\n".join(card(row) for row in rows)
    schema = json.dumps({"local_fields": LOCAL_FIELDS}, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>14-Day Usage Diary | AI Product Teardown</title><style>
:root{{--ink:#17202a;--muted:#64727f;--line:#d7dee5;--paper:#fff;--wash:#f7f8fa;--accent:#0f766e;--warn:#8a4b08}}*{{box-sizing:border-box}}body{{margin:0;background:var(--wash);color:var(--ink);font:14px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}}main{{max-width:1420px;margin:auto;padding:32px 5vw 72px}}.eyebrow{{color:var(--accent);font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}}h1{{margin:9px 0;font:clamp(2rem,4vw,3.6rem)/1.05 Georgia,serif}}.lede{{max-width:900px;color:var(--muted)}}.notice{{margin:20px 0;padding:14px 16px;background:#fff4e5;border-left:3px solid #d9912b;color:var(--warn);font-size:12px;font-weight:750}}.toolbar{{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:22px 0}}button{{padding:9px 12px;border:1px solid var(--accent);border-radius:5px;background:var(--accent);color:#fff;cursor:pointer;font-weight:750}}button.secondary{{background:var(--paper);color:var(--accent)}}.summary{{color:var(--muted);font-size:12px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,560px),1fr));gap:15px}}.day-card{{padding:19px;background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--accent)}}header{{display:flex;align-items:center;gap:8px;flex-wrap:wrap}}header h2{{flex-basis:100%;margin:8px 0 2px;font:23px/1.15 Georgia,serif}}.badge{{padding:3px 7px;background:#f1f3f1;color:var(--warn);font-size:10px;font-weight:800}}.formal,.saved{{color:var(--muted);font-size:11px}}.notice-small{{margin:16px 0 12px;padding:10px 12px;background:#eef4f2;border-left:3px solid var(--accent);color:#315d53;font-size:11px;font-weight:700}}.fields{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;border-top:1px solid var(--line);padding-top:12px}}.fields h3{{grid-column:1/-1;margin:0;font-size:14px}}label{{display:grid;gap:4px;color:var(--muted);font-size:11px;font-weight:700}}label.wide{{grid-column:span 2}}input,textarea{{width:100%;padding:8px;border:1px solid var(--line);background:#fff;color:var(--ink);font:12px/1.45 system-ui,sans-serif}}textarea{{min-height:60px;resize:vertical}}.saved{{display:inline-block;margin-left:8px;color:var(--accent)}}@media(max-width:900px){{.fields{{grid-template-columns:repeat(2,minmax(0,1fr))}}label.wide{{grid-column:1/-1}}}}@media(max-width:580px){{main{{padding-inline:14px}}.fields{{grid-template-columns:1fr}}label.wide{{grid-column:auto}}}}
</style></head><body><main><p class="eyebrow">AI PRODUCT TEARDOWN / 14-DAY USAGE DIARY</p><h1>Observe the workflow before writing the product decision</h1><p class="lede">A candidate-owned diary for the 14 tasks in <code>usage_diary_template.csv</code>. Record what you personally observe, where the evidence lives, and what you would test next.</p><p class="notice">PUBLIC SAMPLE DATA / PERSONAL 14-DAY USE REQUIRED. This workspace does not prove product-market fit, retention, conversion, or a resume-ready result. Formal decision and data statuses remain read-only.</p><div class="toolbar"><button class="secondary" type="button" id="export">Export local diary</button><span id="summary" class="summary"></span></div><section class="grid">{cards}</section></main><script>
const schema={schema};const state=JSON.parse(localStorage.getItem('ai-product-usage-diary')||'{{}}');const fields=schema.local_fields;const get=(day,name)=>document.querySelector(`[data-day="${{day}}\"][data-field="${{name}}"]`);const refresh=()=>document.getElementById('summary').textContent=`${{Object.keys(state).length}} / 14 days have local drafts · formal status remains unchanged`;const load=()=>Object.entries(state).forEach(([day,row])=>fields.forEach((name)=>{{const el=get(day,name);if(el&&row[name]!==undefined)el.value=row[name]}}));const save=(day)=>{{const row={{}};fields.forEach((name)=>row[name]=get(day,name)?.value||'');state[day]=row;localStorage.setItem('ai-product-usage-diary',JSON.stringify(state));document.querySelector(`[data-saved="${{day}}"]`).textContent='Saved locally; CSV and resume status unchanged.';refresh()}};document.querySelectorAll('[data-save]').forEach((button)=>button.addEventListener('click',()=>save(button.dataset.save)));document.getElementById('export').addEventListener('click',()=>{{const payload={{exported_at:new Date().toISOString(),data_status:'LOCAL DRAFT ONLY / PERSONAL 14-DAY USE REQUIRED',destination:'DO NOT WRITE TO data/sample/usage_diary_template.csv',diary:state}};const blob=new Blob([JSON.stringify(payload,null,2)+'\n'],{{type:'application/json'}});const url=URL.createObjectURL(blob);const link=document.createElement('a');link.href=url;link.download='ai-product-usage-diary.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),0)}});load();refresh();
</script></body></html>'''


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a local 14-day usage diary workspace")
    parser.add_argument("--input", type=Path, default=Path("data/sample/usage_diary_template.csv"))
    parser.add_argument("--output", type=Path, default=Path("app/usage_diary_workspace.html"))
    args = parser.parse_args()
    with args.input.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 14:
        raise SystemExit(f"expected 14 diary rows, found {len(rows)}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(rows), encoding="utf-8")
    print(f"wrote {args.output}: days={len(rows)} local_fields={len(LOCAL_FIELDS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
