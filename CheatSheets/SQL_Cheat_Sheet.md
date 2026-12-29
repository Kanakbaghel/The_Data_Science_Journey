# SQL for Data Science: Cheat Sheet

Examples use `employees(id, name, dept_id, salary, hired_on)` and `departments(id, name)`.

## Basic queries

```sql
SELECT dept_id, COUNT(*) AS people, AVG(salary) AS avg_salary
FROM employees
WHERE hired_on >= '2024-01-01'   -- filters rows
GROUP BY dept_id
HAVING COUNT(*) > 5              -- filters groups
ORDER BY avg_salary DESC;
```

## Joins

```sql
-- INNER: only matching rows
SELECT e.name, d.name FROM employees e INNER JOIN departments d ON e.dept_id = d.id;
-- LEFT: every employee, NULL if no department
SELECT e.name, d.name FROM employees e LEFT JOIN departments d ON e.dept_id = d.id;
-- RIGHT: every department, NULL if no employee
SELECT e.name, d.name FROM employees e RIGHT JOIN departments d ON e.dept_id = d.id;
-- FULL: everything from both (not available in MySQL)
SELECT e.name, d.name FROM employees e FULL OUTER JOIN departments d ON e.dept_id = d.id;
```

## Window functions

```sql
SELECT name, dept_id, salary,
  ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS row_num,  -- 1,2,3
  RANK()       OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk,      -- 1,1,3
  LAG(salary)  OVER (PARTITION BY dept_id ORDER BY hired_on)    AS prev_salary,
  LEAD(salary) OVER (PARTITION BY dept_id ORDER BY hired_on)    AS next_salary
FROM employees;
```

## Common Table Expressions (CTEs)

```sql
-- Second highest salary in each department
WITH ranked AS (
  SELECT name, dept_id, salary,
         DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS r
  FROM employees
)
SELECT name, dept_id, salary FROM ranked WHERE r = 2;
```
