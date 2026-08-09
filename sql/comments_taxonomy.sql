-- Lightweight deterministic taxonomy for public sample review text.
SELECT theme, rating, COUNT(*) AS reviews,
       CASE
         WHEN lower(review_text) LIKE '%source%' OR lower(review_text) LIKE '%citation%' THEN 'trust_or_citation'
         WHEN lower(review_text) LIKE '%export%' THEN 'export_friction'
         WHEN lower(review_text) LIKE '%filter%' OR lower(review_text) LIKE '%search%' THEN 'discovery'
         WHEN lower(review_text) LIKE '%chinese%' OR lower(review_text) LIKE '%translated%' THEN 'bilingual'
         ELSE 'other'
       END AS issue_type
FROM reviews GROUP BY theme, rating, issue_type ORDER BY reviews DESC;
