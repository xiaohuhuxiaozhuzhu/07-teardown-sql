# Three Product Requirement Proposals

These are proposed changes for the mother product. No user interview, launch, or lift is claimed.

## 1. Evidence-first digest panel

Goal: make source status, finding, limitation, and review state visible in one scan. Success hypothesis: moderated readers verify claims with less ambiguity. Guardrail: task completion time. Events: `digest_open`, `source_open`, `limitation_expand`.

## 2. Saved reading queue

Goal: let a researcher save a brief with a private note and a next-review date. Non-goal: full reference manager replacement. Success hypothesis: more repeat visits to saved briefs. Events: `queue_add`, `note_save`, `queue_return`. Privacy: local-first or explicit account consent.

## 3. Bilingual claim comparison

Goal: show English and Chinese claim boundaries side by side and flag missing qualifiers. Success hypothesis: bilingual reviewers identify parity errors earlier. Events: `language_toggle`, `parity_flag`, `review_complete`. Release gate: human bilingual review.
