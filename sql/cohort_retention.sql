-- Week-2 retention by signup cohort. This is a synthetic product-analysis fixture.
WITH signups AS (
  SELECT user_id, DATE(event_at) AS signup_date
  FROM events WHERE event_name = 'signup'
), week_two AS (
  SELECT DISTINCT s.user_id
  FROM signups s JOIN events e ON e.user_id = s.user_id
  WHERE e.event_name = 'digest_open' AND DATE(e.event_at) BETWEEN DATE(s.signup_date, '+7 day') AND DATE(s.signup_date, '+14 day')
)
SELECT strftime('%Y-%m', signup_date) AS cohort_month, COUNT(*) AS signups, COUNT(week_two.user_id) AS week_2_active, ROUND(CAST(COUNT(week_two.user_id) AS REAL) / COUNT(*), 3) AS week_2_retention
FROM signups LEFT JOIN week_two ON week_two.user_id = signups.user_id
GROUP BY cohort_month ORDER BY cohort_month;
