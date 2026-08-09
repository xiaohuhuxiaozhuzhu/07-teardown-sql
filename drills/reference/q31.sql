SELECT step, users,
       ROUND(CAST(users AS REAL) / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_order), 0), 3) AS conversion_from_signup
FROM (
  SELECT 'signup' AS step, 1 AS step_order, COUNT(DISTINCT user_id) AS users FROM events WHERE event_name = 'signup'
  UNION ALL SELECT 'digest_open', 2, COUNT(DISTINCT user_id) FROM events WHERE event_name = 'digest_open'
  UNION ALL SELECT 'source_open', 3, COUNT(DISTINCT user_id) FROM events WHERE event_name = 'source_open'
  UNION ALL SELECT 'digest_saved', 4, COUNT(DISTINCT user_id) FROM events WHERE event_name = 'digest_saved'
) funnel
ORDER BY step_order;
