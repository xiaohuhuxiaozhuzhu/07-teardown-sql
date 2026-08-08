# SQL teardown metrics

> Dataset: PUBLIC SAMPLE DATA. These are not product KPIs.

## theme_summary

| theme | reviews | avg_rating | week_2_active_proxy |
| --- | --- | --- | --- |
| trust | 4 | 2.0 | 0.25 |
| bilingual | 2 | 4.0 | 1.0 |
| discovery | 3 | 4.0 | 0.67 |
| workflow | 3 | 4.0 | 0.67 |

## negative_share

| theme | negative_reviews |
| --- | --- |
| trust | 3 |
| workflow | 1 |

## weekly_signal

| month | reviews | avg_rating | active_proxy |
| --- | --- | --- | --- |
| 2026-06 | 12 | 3.33 | 0.58 |

## Interpretation

- Observation: trust has the lowest sample rating and the highest concentration of blocking feedback.
- Observation: workflow feedback mixes weekly return intent with export friction.
- Hypothesis: showing evidence and limitations earlier could improve trust and week-2 activation.
- TODO: validate with instrumented events and interviews before treating these as product decisions.
