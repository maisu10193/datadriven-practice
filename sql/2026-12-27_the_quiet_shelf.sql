-- The Quiet Shelf | DataDriven daily | 2026-12-27 | SQLite
-- Asked in: Oracle
-- Q: Find products that appear in no transaction.

-- Check: transactions.product_id has NULLs
SELECT product_id, product_name, category
FROM products
WHERE product_id NOT IN (SELECT DISTINCT product_id
                         FROM transactions
                         WHERE product_id IS NOT NULL);

-- Learned:
-- - NOT IN + one NULL in the list = no rows at all.
-- - Fix: remove NULLs inside the subquery.
-- - Safer: LEFT JOIN ... WHERE t.product_id IS NULL (pattern #2).
