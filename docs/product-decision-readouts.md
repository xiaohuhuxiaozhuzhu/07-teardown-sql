# Product Decision Readouts / 产品决策复盘

> **PUBLIC SAMPLE DATA / SYNTHETIC DEMO DATA / VERIFY BEFORE CLAIM**
>
> These six readouts are interview practice artifacts. They show how a product
> manager can move from a query or review pattern to a bounded decision. They do
> not describe a shipped feature, user outcome, retention result, conversion
> rate, or experiment winner. Replace the sample evidence with dated, reviewed
> evidence before using any statement as a personal achievement.

## How To Use This Pack / 使用方式

Each case follows the same decision spine:

`Problem -> Observation -> Hypothesis -> Decision -> Trade-off -> Metric contract -> Guardrail -> Instrumentation -> Failure condition -> Next validation`

In an interview, start with the problem and observation, state the uncertainty,
then explain why the decision is reversible. Keep the data status in the answer:
the current rows are `PUBLIC SAMPLE DATA / VERIFY BEFORE CLAIM`.

## Readout 01: Evidence-First Digest Panel / 证据优先摘要面板

**Problem / 问题**

Researchers may understand a digest headline but still hesitate to reuse it
because source status and limitations are discovered too late in the workflow.
The product problem is trust handoff friction, not a lack of account or payment
features.

**Observation / 观察**

The public review fixture separates trust, citation, export, and workflow
friction into different themes. The existing case study and PRD also point to a
source-status handoff as a smaller intervention than a broad platform rebuild.

**Hypothesis / 假设**

Showing source status, evidence level, and limitation text before export may
help a researcher decide whether to reuse a brief with less ambiguity.

**Decision / 决策**

Prioritize a compact evidence-first panel on the digest detail page. The first
version shows source URL, source status, evidence level, limitation, and a
source-open action. It does not add login, payment, or automated citation
claims.

**Trade-off / 权衡**

- Trust information may increase page density and slow scanning.
- A compact panel is less expressive than a full provenance graph.
- A reversible panel preserves the option to expand into a graph only after
  task evidence supports it.

**Metric contract / 指标契约**

- Primary task metric: completion of a moderated “decide whether to reuse” task.
- Product events: `digest_open`, `source_open`, `limitation_expand`,
  `reuse_decision_submitted`.
- Define eligible detail-page exposures, event order, session window, and
  missing-event handling before comparing variants.
- Do not report a lift from the fixture; no verified denominator exists.

**Guardrail / 护栏**

Source-open errors, broken citations, task abandonment, and participant-reported
confusion must not worsen. A missing or stale source keeps the row in review.

**Instrumentation / 埋点**

Record `brief_id`, `source_id`, `evidence_level`, `data_status`, `panel_version`,
`locale`, event timestamp, and an anonymized session key. Never store private
notes or contact details in the event payload.

**Failure condition / 失败条件**

Stop the rollout decision when source URLs are unreachable, the panel renders
without a limitation, the event order is ambiguous, or consent is missing for
the task test. Mark the case `BLOCKED`, not successful.

**Next validation / 下一步验证**

Run a small consented task test with English and Chinese briefs. Compare whether
participants can identify source status and limitations, then log observed
friction and the exact source checked. Keep the outcome qualitative until a
dated evidence ledger exists.

**Evidence / 证据**

`data/sample/reviews.csv`, `docs/product_teardown.md`, `docs/prd.md`

## Readout 02: Diagnose The Provenance Handoff / 诊断来源交接漏斗

**Problem / 问题**

An export count alone cannot explain why a researcher stops using a brief. The
team needs a diagnosable event path before changing acquisition or copy.

**Observation / 观察**

The sample event chain distinguishes digest open, source open, limitation review,
and export. Treating export as the only action hides where provenance friction
may occur.

**Hypothesis / 假设**

If the largest drop is between digest open and source open, provenance
visibility or source relevance may be the first issue to investigate.

**Decision / 决策**

Instrument the handoff and moderate the task before changing acquisition. Add a
diagnostic view that preserves event order and an explicit “source not useful”
reason, while leaving product copy unchanged in the first observation window.

**Trade-off / 权衡**

- More events improve diagnosis but increase schema and QA cost.
- A reason selector can bias feedback toward the options provided.
- A staged diagnostic event contract is safer than inferring intent from a
  single export event.

**Metric contract / 指标契约**

- Funnel steps: eligible detail exposure -> source open -> limitation review ->
  export or reuse decision.
- Declare unique exposure rules, event order, session window, and denominator.
- Break down by locale, source type, and panel version only after minimum data
  quality checks pass.
- A fixture can test query logic; it cannot establish a real drop-off rate.

**Guardrail / 护栏**

Reject duplicate event bursts, impossible event order, missing `brief_id`, and
sessions without an eligible exposure. Preserve raw error counts separately
from user behavior.

**Instrumentation / 埋点**

Use `event_name`, `occurred_at`, `anonymous_session_id`, `brief_id`, `source_id`,
`locale`, `app_version`, and `event_schema_version`. Add a schema changelog row
for every definition change.

**Failure condition / 失败条件**

Do not call the issue a conversion problem when exposures are ineligible,
timestamps are missing, or the event schema changed mid-window without a joinable
version. Revert to qualitative review and document the stop reason.

**Next validation / 下一步验证**

Run the query against a dated, authorized export, inspect a small sample of raw
event sequences, and interview participants who stopped at different steps.

**Evidence / 证据**

`data/sample/events.csv`, `docs/instrumentation.md`, `drills/questions.md`

## Readout 03: Cohort And Guardrail Review / 队列与护栏复盘

**Problem / 问题**

A shortcut can make the first session look better while weakening the recurring
research workflow. The decision must separate first-session activity from return
behavior.

**Observation / 观察**

The schema includes user-level event dates and an active week-two field. This
allows a cohort view to distinguish first-session export from later return
behavior, but the public fixture is not a retention study.

**Hypothesis / 假设**

An export shortcut may increase immediate completion while reducing the habit of
checking source limitations on later sessions.

**Decision / 决策**

Use cohort and guardrail views together before prioritizing the shortcut. Ship a
small reversible prototype only if the task remains source-aware and the return
behavior contract is measurable.

**Trade-off / 权衡**

- A longer observation window delays a fast UI decision.
- Cohort segmentation adds analysis complexity and can overfit sparse samples.
- Keeping the shortcut behind a flag preserves rollback and comparison ability.

**Metric contract / 指标契约**

- Cohort start: first eligible detail exposure in the defined window.
- Primary behavior: source-aware reuse task completion.
- Return check: a documented week-two activity definition, not a guessed
  retention percentage.
- Record inclusion rule, return window, denominator, locale, and feature flag.

**Guardrail / 护栏**

Monitor source-open rate, limitation review rate, invalid citation reports, and
support/feedback flags. Any unreviewed citation or material task confusion
blocks a rollout recommendation.

**Instrumentation / 埋点**

Persist `first_exposure_at`, `return_window`, `feature_flag`, `source_open`,
`limitation_expand`, `reuse_decision_submitted`, and `citation_issue_reported`.
Join to a versioned changelog so behavior changes are not attributed to the
shortcut by default.

**Failure condition / 失败条件**

Do not infer retention from an active-week field without a cohort start and
eligible denominator. Stop when the observation window is incomplete or the
feature flag is not recorded.

**Next validation / 下一步验证**

Create a dated cohort extract, review qualitative notes from early and returning
participants, and decide whether the shortcut should be iterated, held, or
removed. Keep all three outcomes available.

**Evidence / 证据**

`data/sample/schema.sql`, `data/sample/reviews.csv`, `docs/experiment_design.md`

## Readout 04: Refuse A Premature A/B Winner / 拒绝过早宣布 A/B 胜者

**Problem / 问题**

Teams often mistake a small variant difference for evidence. The product
manager needs a clear stop rule that protects users and decision quality.

**Observation / 观察**

The experiment-readiness report blocks a winner claim when eligible exposure is
below the planning gate or guardrails are incomplete. The fixture demonstrates a
readiness contract, not a measured product result.

**Hypothesis / 假设**

Waiting for a complete observation window and reviewing qualitative notes is
more reliable than shipping on a small sample fluctuation.

**Decision / 决策**

Keep the round in `LEARNING` status, collect more eligible exposures, and review
guardrails before any rollout. If the gate cannot be met, document the stop
reason instead of choosing a winner.

**Trade-off / 权衡**

- Waiting costs calendar time and may delay a useful improvement.
- A strict gate reduces false confidence but can under-react to urgent issues.
- A separate emergency path is allowed only for a documented safety or outage
  reason, not for a flattering metric.

**Metric contract / 指标契约**

- Primary metric and event definition are frozen before the round.
- Eligible exposure, unique-user rule, observation period, and planning minimum
  are recorded in the round manifest.
- Guardrails include source integrity, task errors, and complaint signals.
- No winner label is valid without a reviewed export and owner sign-off.

**Guardrail / 护栏**

Check exposure duplication, missing events, source errors, task complaints, and
segment imbalance. A failed guardrail overrides a favorable primary metric.

**Instrumentation / 埋点**

Use a hash-backed round manifest, `variant`, `exposure_id`, `user_key_hash`,
`event_schema_version`, and export timestamp. Keep the manifest immutable after
the round starts.

**Failure condition / 失败条件**

Any incomplete denominator, post-hoc primary metric, missing guardrail, or
unreviewed segment difference keeps the round `BLOCKED`.

**Next validation / 下一步验证**

Freeze the next round manifest, collect the authorized export, run the readiness
checker, and write a human-reviewed readout that may conclude ship, iterate, or
stop. The current sample cannot select among those outcomes.

**Evidence / 证据**

`data/sample/experiment_events.csv`, `scripts/experiment_readiness.py`,
`output/experiment_readiness.md`

## Readout 05: Join Analysis To The Changelog / 将分析连接到版本变更

**Problem / 问题**

When copy, schema, or module behavior changes, a metric movement can be a
release effect rather than a user preference shift. Analysis without release
context invites false attribution.

**Observation / 观察**

The changelog fixture contains version and module changes that can be joined to
review and experiment records. It is a planning fixture and does not prove that
any release changed a real metric.

**Hypothesis / 假设**

A change in export behavior may be explained by a schema or copy change, so the
first investigation should compare event definitions and release timing.

**Decision / 决策**

Require a versioned changelog join in the analysis template. Attribute movement
only after checking release timing, event-schema compatibility, and qualitative
feedback; otherwise report the cause as unknown.

**Trade-off / 权衡**

- Version joins add data maintenance and release discipline.
- Waiting for a clean join slows a narrative but protects credibility.
- A coarse module label is easier to maintain but less diagnostic than a full
  diff, so start coarse and link the detailed diff when available.

**Metric contract / 指标契约**

- Every event row carries `app_version` and `event_schema_version`.
- Every changelog row carries version, effective date, module, change type,
  source URL, owner, and `data_status`.
- Analysis reports the observation window and explicitly lists unknown causes.

**Guardrail / 护栏**

Flag events arriving before a version's effective date, missing changelog rows,
and incompatible schema versions. Do not silently backfill or drop those rows.

**Instrumentation / 埋点**

Join on version and effective date, retain the raw source reference, and append a
`release_context_checked` field to the readout. Keep reviewer and review date
outside private notes.

**Failure condition / 失败条件**

Attribution stops when the release date is unknown, the event schema changed
without migration notes, or the source cannot be verified. The output must say
“cause not established”.

**Next validation / 下一步验证**

Reconcile one authorized event export with the release log, inspect out-of-window
rows, and ask an engineer to confirm schema compatibility before updating a PRD.

**Evidence / 证据**

`data/sample/changelog.csv`, `docs/strategy_map.md`, `docs/schema.md`

## Readout 06: Smallest Reversible PRD / 最小可逆 PRD

**Problem / 问题**

Query output can become a broad feature wishlist. The product manager needs to
turn evidence into a bounded, testable change with explicit non-goals.

**Observation / 观察**

The proposed PRDs connect an evidence field, an event contract, a guardrail, and
a moderated task. The local prototype is a design artifact, not a shipped
feature.

**Hypothesis / 假设**

A small evidence-first panel can test the trust hypothesis before broader account
or subscription work consumes engineering capacity.

**Decision / 决策**

Write the smallest reversible PRD: one detail-page panel, one source-open path,
one limitation display, explicit acceptance events, and a feature flag. Non-goals
are account, payment, automated fact-checking, and platform publishing.

**Trade-off / 权衡**

- A narrow scope may miss adjacent workflow issues.
- Reversibility lowers delivery risk but limits immediate surface area.
- Explicit non-goals make prioritization defensible and leave follow-up options.

**Metric contract / 指标契约**

Each acceptance criterion maps to a schema field and event: panel rendered,
source opened, limitation understood in a moderated task, and reuse decision
recorded. Define denominator, locale, version, and evidence status before any
quantitative comparison.

**Guardrail / 护栏**

The panel must not show unsupported claims, hide a limitation, break keyboard
navigation, or expose a private source. Accessibility and source integrity are
release gates.

**Instrumentation / 埋点**

Track `panel_rendered`, `source_open`, `limitation_expand`, and
`reuse_decision_submitted` with `brief_id`, `source_id`, `panel_version`, locale,
and schema version. Store no raw participant identity.

**Failure condition / 失败条件**

Pause the prototype when acceptance events cannot be reliably emitted, source
status is not reviewable, or a task participant cannot understand the limitation.

**Next validation / 下一步验证**

Have a researcher review the PRD, run a consented task, capture one dated source
check per brief, and update the evidence ledger. Only then decide whether to
iterate the panel or reject the hypothesis.

**Evidence / 证据**

`docs/three_prds.md`, `docs/prd.md`, `docs/prototype.html`

## Interview-Safe Closing / 面试安全表述

> I built a SQL-to-product practice pack from public sample data. I separated
> observations from hypotheses, added metric and guardrail contracts, and kept
> the decision reversible. The local validators pass, but I do not claim a user
> outcome until a dated export, consented test, and human review are attached.

This wording is intentionally conservative. Replace it only through the shared
claim registry and evidence ledger after verification.

