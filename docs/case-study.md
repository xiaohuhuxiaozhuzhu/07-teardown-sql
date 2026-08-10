# Case Study: Evidence-first Product Teardown

## Problem

Product conclusions are weak when they are based on a few anecdotes without a reproducible query, event contract, or validation plan.

## Product decision

Connect review themes, event funnel, cohort retention, RICE prioritization, PRDs, instrumentation, and an experiment design in one chain.

## Evidence

- Public sample reviews and events.
- Funnel, cohort, taxonomy, and changelog SQL templates.
- 40-question drill list and result-set checker.
- Three PRD proposals and a small HTML prototype.
- SQLite/DuckDB-compatible `changelog` and experiment-event tables with sample imports.
- Reference/checker coverage for funnel, variant-conversion, and changelog questions.
- 14-day usage diary, interview/churn coding kit, strategy map, experiment contract, and offline public-review importer.

Sample outputs are not product KPIs and do not replace interviews or real event data.

## Decision log

- **Observation:** A review theme alone cannot show whether a product problem is
  frequent, where users drop, or which intervention is worth building.
- **Hypothesis:** Joining taxonomy, event definitions, SQL checks, and an
  experiment contract will make the path from evidence to PRD reproducible.
- **Decision:** Keep Observation, Hypothesis, Decision, metric contract,
  instrumentation, and sample-size gate as separate fields in every case.
- **Trade-off:** The workflow takes longer than writing a feature idea, but it
  exposes denominator, sample-size, and evidence gaps before prioritization.

## Artifact flow

Public sample reviews/events -> schema and data dictionary -> SQL query/checker
-> funnel/cohort/taxonomy insight -> RICE/strategy map -> PRD and prototype ->
experiment readiness gate. The PM case review workspace keeps personal SQL and
reasoning separate from the formal case fields.

## Failure and fallback

Mismatched result sets, small samples, missing event definitions, or copied
reference SQL keep a practice row unchecked. The fallback is to document the
uncertainty, propose the smallest next query or interview, and avoid a winner or
resume claim.

## Interview-safe framing

I can show how an observation becomes a decision and how the gate prevents
overinterpretation. I cannot claim a feature shipped, retention improved, or a
conversion result until my own SQL, usage diary, interviews, and dated product
evidence are reviewed.

## Next experiment

Complete the SQL answers without reference queries, then moderate five research tasks against the evidence-first panel.
