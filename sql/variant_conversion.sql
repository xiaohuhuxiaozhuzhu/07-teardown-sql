-- PUBLIC SAMPLE DATA. Conversion is a fixture calculation, not an experiment result.
SELECT variant,
       COUNT(DISTINCT CASE WHEN event_name = 'exposure' THEN user_id END) AS exposed_users,
       COUNT(DISTINCT CASE WHEN event_name = 'export_click' THEN user_id END) AS converted_users,
       ROUND(CAST(COUNT(DISTINCT CASE WHEN event_name = 'export_click' THEN user_id END) AS REAL) /
             NULLIF(COUNT(DISTINCT CASE WHEN event_name = 'exposure' THEN user_id END), 0), 3) AS conversion_rate
FROM experiment_events
GROUP BY variant
ORDER BY variant;
