# Experiment Readiness Gate

> PUBLIC SAMPLE DATA. This report is a pre-decision check, not an A/B test result or significance claim.

- Planning minimum: 30 eligible exposure users per variant.
- Planned observation period: at least 7 days after a stable release.
- Primary metric: export clicks divided by eligible exposures.
- Guardrails: source-open completion, missing-source flags, task completion time, and reviewer confusion.

## Variant gate

| Variant | Exposed users | Export users | Fixture rate | Sample gate | Decision status |
| --- | ---: | ---: | ---: | --- | --- |
| A | 3 | 2 | 0.667 | TODO: collect more eligible exposure | DO NOT CALL A WINNER |
| B | 4 | 1 | 0.250 | TODO: collect more eligible exposure | DO NOT CALL A WINNER |

## Product decision protocol

1. Freeze the variant definition and event schema before looking at results.
2. Confirm that each user has one exposure and that the observation window is complete.
3. Review guardrails and qualitative notes alongside the primary metric.
4. Only after the planning gate passes, run a formal power analysis and choose a confidence method.
5. If the gate fails, record the learning as a hypothesis and do not update the resume with a lift number.
