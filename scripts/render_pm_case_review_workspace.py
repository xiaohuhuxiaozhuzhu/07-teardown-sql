"""Render a browser-local SQL-to-PRD case review workspace."""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path


LOCAL_FIELDS = (
    "sql_attempt",
    "checker_command",
    "checker_result",
    "personal_observation",
    "personal_hypothesis",
    "personal_decision",
    "personal_metric_contract",
    "tradeoff",
    "evidence_location",
    "next_validation",
    "confidence",
    "stop_reason",
)
FORMAL_FIELDS = ("observation", "hypothesis", "decision", "metric_contract", "data_status")
ROOT = Path(__file__).resolve().parents[1]
SECRET_PATTERN = re.compile(
    r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)",
    re.I,
)


def esc(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def value(value: object) -> str:
    if isinstance(value, list):
        return ", ".join(str(item) for item in value)
    return str(value or "")


def control(field: str) -> str:
    labels = {
        "sql_attempt": "Personal SQL attempt",
        "checker_command": "Checker command used",
        "checker_result": "Checker result / row-set note",
        "personal_observation": "Personal Observation",
        "personal_hypothesis": "Personal Hypothesis",
        "personal_decision": "Personal Decision",
        "personal_metric_contract": "Personal metric contract",
        "tradeoff": "Trade-off and non-goal",
        "evidence_location": "Evidence location",
        "next_validation": "Next validation",
        "confidence": "Confidence and open question",
        "stop_reason": "Stop reason",
    }
    hints = {
        "sql_attempt": "Write the query yourself. Do not paste reference SQL.",
        "checker_command": "For example, the local check_answer.py command after your attempt",
        "checker_result": "Record PASS/FAIL and the result-set mismatch, not a guessed answer",
        "personal_observation": "What did your query or evidence actually show?",
        "personal_hypothesis": "What product hypothesis follows, and what does not follow?",
        "personal_decision": "What would you prioritize, defer, or instrument?",
        "personal_metric_contract": "Event, denominator, window, guardrail, and missing-event handling",
        "tradeoff": "What did you deliberately not build or claim?",
        "evidence_location": "Repository path, query output, or anonymized review ID",
        "next_validation": "One user, event, or experiment check required next",
        "confidence": "Confidence level plus the uncertainty that could change the decision",
        "stop_reason": "Why the case remains TODO or why analysis must stop",
    }
    wide = field in {"sql_attempt", "checker_result", "personal_observation", "personal_hypothesis", "personal_decision", "personal_metric_contract", "tradeoff", "evidence_location", "next_validation", "confidence", "stop_reason"}
    tag = "textarea" if wide else "input"
    if tag == "textarea":
        element = f'<textarea data-local-field="{esc(field)}" placeholder="{esc(hints[field])}"></textarea>'
    else:
        element = f'<input type="text" data-local-field="{esc(field)}" placeholder="{esc(hints[field])}">' 
    return f'<label class="{"wide" if wide else ""}">{esc(labels[field])}{element}</label>'


def card(case: dict[str, object]) -> str:
    case_id = str(case.get("id", ""))
    refs = " / ".join(str(ref) for ref in case.get("evidence_refs", []))
    return f'''<article class="case-card" data-case-card data-case-id="{esc(case_id)}">
<header><span class="eyebrow">CASE {esc(case_id)}</span><span class="badge">PERSONAL REWRITE REQUIRED</span><h2>{esc(case.get("interview_question"))}</h2></header>
<p class="boundary">{esc(case.get("data_status"))}</p><p class="warning">PUBLIC SAMPLE DATA / PERSONAL WORK REQUIRED. Formal case-pack text is read-only. This workspace does not show answer keys, generate an answer, claim retention/conversion, or update the practice log.</p>
<dl class="formal"><div><dt>Formal Observation</dt><dd>{esc(case.get("observation"))}</dd></div><div><dt>Formal Hypothesis</dt><dd>{esc(case.get("hypothesis"))}</dd></div><div><dt>Formal Decision</dt><dd>{esc(case.get("decision"))}</dd></div><div><dt>Metric contract</dt><dd>{esc(case.get("metric_contract"))}</dd></div><div><dt>Evidence refs</dt><dd><code>{esc(refs)}</code></dd></div><div><dt>Formal data status</dt><dd>{esc(case.get("data_status"))}</dd></div></dl>
<section class="local-fields"><h3>Candidate-owned practice draft</h3>{''.join(control(field) for field in LOCAL_FIELDS)}</section><div class="actions"><button type="button" data-save>Save local case draft</button><span data-saved></span></div>
</article>'''


def render(cases: list[dict[str, object]]) -> str:
    cards = "\n".join(card(case) for case in cases)
    schema = json.dumps({"local_fields": LOCAL_FIELDS, "formal_fields": FORMAL_FIELDS}, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SQL to PRD Case Review</title><style>
:root{{--ink:#17211f;--muted:#68736f;--line:#d8d8cf;--paper:#fbfaf6;--wash:#f1f0ea;--green:#245f52;--amber:#a4612d;--red:#8f3f38}}*{{box-sizing:border-box}}body{{margin:0;background:var(--wash);color:var(--ink);font:14px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}}main{{max-width:1420px;margin:auto;padding:34px 5vw 72px}}.eyebrow{{color:var(--green);font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}}h1{{max-width:1000px;margin:9px 0;font:clamp(2rem,4vw,3.8rem)/1.05 Georgia,serif}}.lede{{max-width:940px;color:var(--muted)}}.notice{{margin:20px 0;padding:13px 15px;border:1px solid #e0c891;background:#fff8e7;color:#65441c;font-size:12px;font-weight:700}}.toolbar{{display:flex;gap:9px;flex-wrap:wrap;margin:22px 0}}.toolbar input,.toolbar select{{padding:9px;border:1px solid var(--line);background:var(--paper);color:var(--ink)}}.toolbar input{{flex:1 1 300px}}.summary{{align-self:center;color:var(--muted);font-size:12px}}.board{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,570px),1fr));gap:15px}}.case-card{{padding:19px;background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--amber)}}.case-card[hidden]{{display:none}}header{{display:flex;align-items:center;gap:8px;flex-wrap:wrap}}header h2{{flex-basis:100%;margin:8px 0 0;font:22px/1.18 Georgia,serif}}.badge{{padding:3px 6px;background:#fff0ed;color:#762c2c;font-size:10px;font-weight:800}}.boundary,dt,small{{color:var(--muted);font-size:11px}}.boundary{{color:var(--amber);font-weight:750}}.warning{{padding:10px 12px;background:#fff0ed;border-left:3px solid var(--red);color:#762c2c;font-size:12px;font-weight:700}}.formal{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:15px 0;padding:13px 0;border-block:1px solid #e4e5df}}.formal div{{min-width:0}}dt{{font-weight:800;text-transform:uppercase;letter-spacing:.05em}}dd{{margin:3px 0;overflow-wrap:anywhere}}code{{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:12px}}.local-fields{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px}}.local-fields h3{{grid-column:1/-1;margin:0;font-size:14px}}label{{display:grid;gap:4px;color:var(--muted);font-size:11px;font-weight:700}}label.wide{{grid-column:span 2}}input,textarea{{width:100%;padding:8px;border:1px solid var(--line);background:#fff;color:var(--ink);font:12px/1.45 system-ui,sans-serif}}textarea{{min-height:70px;resize:vertical}}.actions{{display:flex;align-items:center;gap:9px;margin-top:11px}}button{{padding:9px 12px;border:1px solid var(--green);border-radius:5px;background:var(--green);color:#fff;cursor:pointer;font-weight:750}}button.secondary{{background:var(--paper);color:var(--green)}}small{{color:var(--green);min-height:18px}}@media(max-width:900px){{.formal,.local-fields{{grid-template-columns:repeat(2,minmax(0,1fr))}}label.wide{{grid-column:1/-1}}}}@media(max-width:580px){{main{{padding-inline:14px}}.formal,.local-fields{{grid-template-columns:1fr}}label.wide{{grid-column:auto}}}}
</style></head><body><main><p class="eyebrow">SQL TO PRD / CASE REVIEW</p><h1>Write the query, then make the product decision</h1><p class="lede">Six evidence-linked cases connect SQL practice to product framing. Use the local fields to write your own query and decision spine without exposing reference SQL or inventing a product outcome.</p><p class="notice">PUBLIC SAMPLE DATA / PERSONAL REWRITE REQUIRED. This page stores browser-local drafts only. Run the checker yourself after downloading or saving a SQL file; formal case-pack fields and data status remain unchanged.</p><div class="toolbar"><input id="search" type="search" placeholder="Search case, question, evidence, or decision"><button class="secondary" type="button" id="export">Export local case drafts</button><span id="summary" class="summary"></span></div><section class="board" id="board">{cards}</section></main><script>
const schema={schema};const key='sql-to-prd-case-drafts:v1';const drafts=JSON.parse(localStorage.getItem(key)||'{{}}');const fields=schema.local_fields;const cards=[...document.querySelectorAll('[data-case-card]')];const load=()=>cards.forEach((card)=>{{const draft=drafts[card.dataset.caseId]||{{}};fields.forEach((field)=>{{const input=card.querySelector(`[data-local-field="${{field}}"]`);if(input&&draft[field]!==undefined)input.value=draft[field]}})}});const refresh=()=>{{const query=document.getElementById('search').value.toLowerCase();let shown=0;cards.forEach((card)=>{{const ok=!query||card.textContent.toLowerCase().includes(query);card.hidden=!ok;if(ok)shown++}});document.getElementById('summary').textContent=`${{shown}} / ${{cards.length}} cases shown | personal answer remains separate`}};cards.forEach((card)=>card.querySelector('[data-save]').addEventListener('click',()=>{{const draft={{}};fields.forEach((field)=>{{const input=card.querySelector(`[data-local-field="${{field}}"]`);draft[field]=input?input.value:''}});drafts[card.dataset.caseId]={{...draft,case_id:card.dataset.caseId,saved_at:new Date().toISOString(),data_status:'LOCAL DRAFT ONLY / PERSONAL REWRITE REQUIRED'}};localStorage.setItem(key,JSON.stringify(drafts));card.querySelector('[data-saved]').textContent='Saved locally; case pack, practice log, and resume gate unchanged.'}}));document.getElementById('search').addEventListener('input',refresh);document.getElementById('export').addEventListener('click',()=>{{const payload={{exported_at:new Date().toISOString(),source:'data/sample/pm_case_pack.json',data_status:'LOCAL DRAFT ONLY / PERSONAL REWRITE REQUIRED',drafts}};const blob=new Blob([JSON.stringify(payload,null,2)+'\n'],{{type:'application/json'}});const url=URL.createObjectURL(blob);const link=document.createElement('a');link.href=url;link.download='sql-to-prd-case-drafts.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),0)}});load();refresh();
</script></body></html>'''


def main() -> int:
    parser = argparse.ArgumentParser(description="Render the SQL-to-PRD PM case review workspace")
    parser.add_argument("--input", type=Path, default=Path("data/sample/pm_case_pack.json"))
    parser.add_argument("--output", type=Path, default=Path("app/pm_case_review_workspace.html"))
    args = parser.parse_args()
    try:
        cases = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"input error: {exc}") from exc
    if not isinstance(cases, list) or not cases:
        raise SystemExit("case pack must be a non-empty list")
    if SECRET_PATTERN.search(json.dumps(cases, ensure_ascii=False)):
        raise SystemExit("secret-like material detected in input")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(cases), encoding="utf-8")
    print(f"wrote {args.output}: cases={len(cases)} local_fields={len(LOCAL_FIELDS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
