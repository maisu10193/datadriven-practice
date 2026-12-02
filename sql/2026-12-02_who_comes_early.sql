-- Who Comes Early | DataDriven daily | 2026-12-02 | SQLite
-- Q: Per year, average signups per month for Jan-Jul, earliest year first.

-- Prep: check unique user_id, NULLs in email, distinct months
-- SELECT COUNT(DISTINCT user_id), COUNT(DISTINCT email) FROM users;
-- Step 1: Month and year of signup, keep months 1-7
WITH t1 AS (SELECT user_id, signup_date,
                   MONTH(signup_date) AS signup_month,
                   YEAR(signup_date) AS signup_year
            FROM users WHERE MONTH(signup_date) < 8)
-- Step 2: Count signups / 7, earliest year first
SELECT signup_year, ROUND(COUNT(user_id) / 7.0, 4) AS avg_monthly_signups
FROM t1
GROUP BY signup_year
ORDER BY signup_year;

-- Learned:
-- - Use 7.0 not 7, or the decimals disappear (17/7 = 2, 17/7.0 = 2.43).
-- - Divide first, then ROUND. ROUND can't bring lost decimals back.
-- - Always divide by 7, even if some months have no signups.
-- - Editor runs only 1 query: put all checks in one SELECT.
-- - WHERE can't use names made in SELECT: write MONTH(...) again.
