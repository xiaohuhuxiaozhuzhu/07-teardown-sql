# SQL Drill Specification (40 questions)

> All rows are `PUBLIC SAMPLE DATA`. Practice categories: Q01-Q10 aggregation, Q11-Q20 joins and text, Q21-Q30 windows and cohorts, Q31-Q34 event funnels and experiments, Q35-Q40 taxonomy, feedback, and changelog analysis.

All questions use the local `reviews` schema and are practice prompts. Answers should be written and checked against DuckDB or SQLite before being described as completed work.

1. Count all reviews.
2. Count distinct users.
3. Average rating overall.
4. Rating distribution by value.
5. Reviews by source.
6. Reviews by month.
7. Lowest-rated themes.
8. Highest-rated themes with at least two rows.
9. Negative-review share by theme.
10. Average week-2 active proxy by theme.
11. Join a theme summary to its negative count.
12. Rank themes by average rating.
13. Rank themes by negative share.
14. Find users with more than one review.
15. Find the first review month.
16. Find the latest review month.
17. Compare rating by source and month.
18. Count reviews containing "export".
19. Count reviews containing "trust".
20. Extract a normalized month cohort.
21. Build a month-over-month review count change.
22. Build a month-over-month rating change.
23. Calculate a simple activation proxy by theme.
24. Compare active proxy for ratings 1-2 vs 4-5.
25. Identify themes with both low rating and low activation proxy.
26. Calculate cumulative review count by month.
27. Find the median rating using a window-function approach.
28. Find the top theme per source.
29. Flag months with more than the average review volume.
30. Calculate each theme's share of all reviews.
31. Build a review funnel from source_open to export_click (requires event table).
32. Calculate activation by signup cohort (requires event table).
33. Calculate week-2 retention by cohort (requires event table).
34. Compare variant A/B conversion (requires experiment table).
35. Segment comments into trust, export, workflow, and other.
36. Count unresolved feedback by theme (requires status field).
37. Find the most common words after a stopword list (external text step).
38. Compare review sentiment proxy with rating (human-coded only).
39. Produce a changelog timeline from release events (requires changelog table).
40. Write an answer-check query that verifies expected row count and sort order.

`TODO: add reference answers and automated checker after the 40 questions are solved.`
