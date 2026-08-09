SELECT product, strftime('%Y-%m', released_at) AS release_month, version, change_type, module
FROM changelog ORDER BY released_at, version;
