-- PUBLIC SAMPLE DATA. Replace event names with the verified tracking contract.
WITH steps AS (
  SELECT 'signup' AS step, 1 AS step_order UNION ALL
  SELECT 'digest_open', 2 UNION ALL
  SELECT 'source_open', 3 UNION ALL
  SELECT 'digest_saved', 4
), users AS (
  SELECT step, step_order, COUNT(DISTINCT events.user_id) AS users
  FROM steps LEFT JOIN events ON events.event_name = steps.step
  GROUP BY step, step_order
)
SELECT step, users, ROUND(CAST(users AS REAL) / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_order), 0), 3) AS conversion_from_signup
FROM users ORDER BY step_order;
