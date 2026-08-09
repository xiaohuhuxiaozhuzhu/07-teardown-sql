-- Changelog schema is intentionally separate from reviews; populate from public release notes.
-- Expected fields: product, released_at, version, change_type, module, source_url.
SELECT product, strftime('%Y-%m', released_at) AS release_month, change_type, module, COUNT(*) AS changes
FROM changelog GROUP BY product, release_month, change_type, module ORDER BY release_month, product;
