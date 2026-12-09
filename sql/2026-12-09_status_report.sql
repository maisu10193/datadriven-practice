-- Status Report | DataDriven daily | 2026-12-09 | SQLite
-- Asked in: Tata Consultancy Services
-- Q: Per status, order count and avg profit, only orders with a region.
--    Keep statuses with 24+ orders, highest avg profit first.

-- Check: distinct status, distinct order_id
-- Step 1: Remove orders with no region, count + avg profit per status
SELECT status, COUNT(*) AS order_count, AVG(profit) AS avg_profit
FROM orders
WHERE status IS NOT NULL AND region IS NOT NULL
GROUP BY status HAVING COUNT(*) >= 24
ORDER BY AVG(profit) DESC;

-- Learned:
-- - "Never tagged to a region" = region is empty -> filter on region.
-- - Read the wording slowly: it tells you which column to filter.
-- - Name columns like the target (order_count).
