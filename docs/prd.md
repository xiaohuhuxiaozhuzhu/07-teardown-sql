# PRD: evidence-first digest panel

## Problem

Readers cannot quickly distinguish a supported finding from an editorial interpretation. This creates trust friction and makes a useful digest harder to reuse.

## Goal and non-goals

Goal: make provenance and limitations visible within one scan. Non-goals: accounts, payments, full-text licensing, or automated publication.

## Requirements

- Show source status, source link, and retrieval date beside the finding.
- Show a limitation block with an explicit human-review state.
- Keep English and Chinese fields aligned; flag missing parity in the EvalKit.
- Emit `digest_open`, `source_open`, `limitation_expand`, and `export_click` events.

## Acceptance criteria

- A user can identify the source and limitation without leaving the detail view.
- Missing source blocks the distribution-ready state.
- Events include `digest_id`, `topic`, `language`, and an anonymous session id.

## Experiment

Compare the current compact card with the evidence-first panel. Primary metric: source-open rate among digest opens. Guardrail: task completion time and reported comprehension in a small moderated test.

## Validation status

This is a proposed change. No production lift is claimed. TODO: recruit five target researchers and run the moderated test.
