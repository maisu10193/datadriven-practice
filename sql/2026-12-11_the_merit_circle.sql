-- The Merit Circle | DataDriven daily | 2026-12-11 | T-SQL
-- Asked in: Google
-- Q: 10 lowest-rated products (skip unrated), ties by product name.

-- Check: SELECT rating, COUNT(*) FROM products GROUP BY rating ORDER BY rating;
SELECT TOP 10 product_name, rating
FROM products
WHERE rating IS NOT NULL
ORDER BY rating, product_name;

-- Learned:
-- - "Waiting on first rating" = rating is NULL (check for 0 too).
-- - Ties: add a 2nd column to ORDER BY (rating, product_name).
-- - T-SQL uses TOP 10, SQLite uses LIMIT 10.
-- - 1 and 1.0 are the same number, no need to format.
-- - Preview data can differ from Run: if the logic matches the task, Submit.
