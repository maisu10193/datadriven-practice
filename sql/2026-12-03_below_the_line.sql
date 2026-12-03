-- Below the Line | DataDriven daily | 2026-12-03 | SQLite | Hard
-- Q: Count 2026 runs with 'low' severity (severity is free text).

-- Check: distinct severity values and years first
-- SELECT DISTINCT severity FROM dq_checks;
-- SELECT DISTINCT YEAR(run_at) FROM dq_checks;
SELECT COUNT(*) AS low_severity_count
FROM dq_checks
WHERE YEAR(run_at) = 2026 AND severity = 'low';

-- Learned:
-- - Hard part was the wording: "free text" and "full timestamp".
-- - Checking distinct values first made it easy.
-- - Free text in real life: LOWER(TRIM(severity)) = 'low'
--   catches 'Low', 'LOW', ' low '.
-- - Timestamp: use YEAR(run_at) = 2026, not run_at = '2026'.
