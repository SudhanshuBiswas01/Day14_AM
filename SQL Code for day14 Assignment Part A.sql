SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS projects CASCADE;
DROP TABLE IF EXISTS employees CASCADE;
DROP TABLE IF EXISTS departments CASCADE;
use mysql;
CREATE TABLE departments (
    dept_id   INT AUTO_INCREMENT  PRIMARY KEY,
    dept_name VARCHAR(50)  NOT NULL,
    budget    NUMERIC(12, 2),
    location  VARCHAR(50)
);

CREATE TABLE employees (
    emp_id    INT AUTO_INCREMENT PRIMARY KEY,
    emp_name  VARCHAR(100) NOT NULL,
    dept_id   INT REFERENCES departments(dept_id),
    salary    NUMERIC(10, 2),
    hire_date DATE,
    job_title VARCHAR(50)
);

INSERT INTO departments (dept_name, budget, location) VALUES
    ('Engineering', 500000.00, 'Bangalore'),
    ('Marketing',   200000.00, 'Mumbai'),
    ('HR',           50000.00, 'Delhi'),
    ('Finance',     300000.00, 'Chennai'),
    ('Sales',        80000.00, 'Hyderabad');

INSERT INTO employees (emp_name, dept_id, salary, hire_date, job_title) VALUES
    ('Arjun Mehta',     1, 95000.00, '2021-03-15', 'Senior Engineer'),
    ('Priya Sharma',    1, 82000.00, '2022-07-01', 'Software Engineer'),
    ('Ravi Kumar',      2, 68000.00, '2020-11-20', 'Marketing Lead'),
    ('Sneha Patel',     2, 54000.00, '2023-01-10', 'Marketing Analyst'),
    ('Deepak Joshi',    3, 60000.00, '2019-06-05', 'HR Manager'),
    ('Anita Nair',      3, 48000.00, '2021-09-12', 'HR Executive'),
    ('Vikram Singh',    4, 88000.00, '2020-04-22', 'Finance Head'),
    ('Pooja Reddy',     4, 72000.00, '2022-02-18', 'Finance Analyst'),
    ('Karan Verma',     5, 65000.00, '2021-12-01', 'Sales Manager'),
    ('Meena Iyer',      5, 51000.00, '2023-05-30', 'Sales Executive'),
    ('Nikhil Desai',    1, 77000.00, '2022-10-14', 'DevOps Engineer'),
    ('Sonal Gupta',  NULL, 59000.00, '2023-08-01', 'Intern');

SELECT *
FROM employees;

SELECT * 
FROM departments;

SELECT emp_name,
       job_title,
       salary
FROM employees;

SELECT emp_name,
       salary
FROM employees
WHERE salary > 60000;

SELECT emp_name,
       salary,
       job_title
FROM employees
WHERE salary > 70000
  AND dept_id = 1;

SELECT emp_name,
       dept_id,
       job_title
FROM employees
WHERE dept_id = 2
   OR dept_id = 3;

SELECT emp_name,
       salary
FROM employees
ORDER BY salary DESC;

SELECT emp_name,
       salary
FROM employees
ORDER BY salary DESC
LIMIT 5;

SELECT COUNT(*) AS total_employees
FROM employees;

SELECT ROUND(AVG(salary), 2) AS avg_salary
FROM employees;

SELECT MAX(salary) AS max_salary,
       MIN(salary) AS min_salary
FROM employees;

SELECT dept_id,
       COUNT(*) AS emp_count,
       ROUND(AVG(salary), 2) AS avg_salary
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
ORDER BY dept_id;

SELECT dept_id,
       ROUND(AVG(salary), 2) AS avg_salary
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING AVG(salary) > 65000;

SELECT e.emp_name,
       d.dept_name,
       e.salary
FROM employees AS e
INNER JOIN departments AS d
    ON e.dept_id = d.dept_id;

SELECT e.emp_name,
       d.dept_name,
       e.salary
FROM employees AS e
LEFT JOIN departments AS d
    ON e.dept_id = d.dept_id;

SELECT e.emp_name,
       d.dept_name,
       d.budget
FROM employees AS e
RIGHT JOIN departments AS d
    ON e.dept_id = d.dept_id;

-- EXPLAIN
SELECT emp_name,
       salary
FROM employees
WHERE salary > 60000;

-- EXPLAIN
SELECT e.emp_name,
       d.dept_name,
       e.salary
FROM employees AS e
INNER JOIN departments AS d
    ON e.dept_id = d.dept_id;

-- EXPLAIN
SELECT dept_id,
       ROUND(AVG(salary), 2) AS avg_salary
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING AVG(salary) > 65000;

CREATE TABLE projects (
    project_id   INT AUTO_INCREMENT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    lead_emp_id  INT REFERENCES employees(emp_id),
    budget       NUMERIC(12, 2),
    start_date   DATE,
    end_date     DATE
);

INSERT INTO projects (project_name, lead_emp_id, budget, start_date, end_date) VALUES
    ('AI Chatbot Platform',   1, 180000.00, '2024-01-10', '2024-06-30'),
    ('Brand Redesign',        3,  75000.00, '2024-02-01', '2024-05-31'),
    ('HR Automation Tool',    5,  60000.00, '2024-03-15', '2024-09-30'),
    ('Financial Dashboard',   7, 120000.00, '2024-01-20', '2024-07-15'),
    ('Sales CRM Integration', 9,  90000.00, '2024-04-01', '2024-10-31');

SELECT e.emp_name,
       d.dept_name,
       d.budget       AS dept_budget,
       p.project_name,
       p.budget       AS project_budget
FROM projects AS p
INNER JOIN employees AS e
    ON p.lead_emp_id = e.emp_id
INNER JOIN departments AS d
    ON e.dept_id = d.dept_id;

SELECT d.dept_name,
       d.budget            AS dept_budget,
       SUM(p.budget)       AS total_project_budget
FROM departments AS d
INNER JOIN employees AS e
    ON e.dept_id = d.dept_id
INNER JOIN projects AS p
    ON p.lead_emp_id = e.emp_id
GROUP BY d.dept_name, d.budget
HAVING SUM(p.budget) > d.budget;

SELECT e.emp_name,
       e.salary,
       d.dept_name,
       dept_stats.dept_avg_salary
FROM employees AS e
INNER JOIN departments AS d
    ON e.dept_id = d.dept_id
INNER JOIN (
    SELECT dept_id,
           ROUND(AVG(salary), 2) AS dept_avg_salary
    FROM employees
    WHERE dept_id IS NOT NULL
    GROUP BY dept_id
) AS dept_stats
    ON e.dept_id = dept_stats.dept_id
WHERE e.salary > (SELECT AVG(salary) FROM employees);

SELECT dept_id,
       AVG(salary) AS avg_sal
FROM employees
GROUP BY dept_id
HAVING AVG(salary) > 70000;
