-- Raise Season | DataDriven daily | 2026-12-28 | T-SQL
-- Asked in: Cognizant
-- Q: Top 10 highest-paid employees in each department, by department then salary.

-- Check: distinct departments, NULL salaries (none)
WITH t1 AS (SELECT department, employee_id, emp_name, salary,
                   ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
            FROM employees)
SELECT department, employee_id, emp_name, salary
FROM t1
WHERE rnk <= 10
ORDER BY department, salary DESC;

-- Learned:
-- - OVER (PARTITION BY ... ORDER BY ...): partition first, then order.
-- - "Top N per group" = rank in a CTE, filter outside.
-- - Ties: ROW_NUMBER = exactly N; RANK = include ties. Say which in interviews.
-- - Output showed same names with ids 89 and 10000189: possible duplicates, flag it.
