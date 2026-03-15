import pandas as pd
import numpy as np

departments_data = {
    'dept_id':   [1, 2, 3, 4, 5],
    'dept_name': ['Engineering', 'Marketing', 'HR', 'Finance', 'Sales'],
    'budget':    [500000.00, 200000.00, 50000.00, 300000.00, 80000.00],
    'location':  ['Bangalore', 'Mumbai', 'Delhi', 'Chennai', 'Hyderabad']
}

employees_data = {
    'emp_id':    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'emp_name':  ['Arjun Mehta', 'Priya Sharma', 'Ravi Kumar', 'Sneha Patel',
                  'Deepak Joshi', 'Anita Nair', 'Vikram Singh', 'Pooja Reddy',
                  'Karan Verma', 'Meena Iyer', 'Nikhil Desai', 'Sonal Gupta'],
    'dept_id':   [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 1, None],
    'salary':    [95000, 82000, 68000, 54000, 60000, 48000,
                  88000, 72000, 65000, 51000, 77000, 59000],
    'hire_date': pd.to_datetime(['2021-03-15', '2022-07-01', '2020-11-20', '2023-01-10',
                                 '2019-06-05', '2021-09-12', '2020-04-22', '2022-02-18',
                                 '2021-12-01', '2023-05-30', '2022-10-14', '2023-08-01']),
    'job_title': ['Senior Engineer', 'Software Engineer', 'Marketing Lead', 'Marketing Analyst',
                  'HR Manager', 'HR Executive', 'Finance Head', 'Finance Analyst',
                  'Sales Manager', 'Sales Executive', 'DevOps Engineer', 'Intern']
}

projects_data = {
    'project_id':   [1, 2, 3, 4, 5],
    'project_name': ['AI Chatbot Platform', 'Brand Redesign', 'HR Automation Tool',
                     'Financial Dashboard', 'Sales CRM Integration'],
    'lead_emp_id':  [1, 3, 5, 7, 9],
    'budget':       [180000, 75000, 60000, 120000, 90000],
    'start_date':   pd.to_datetime(['2024-01-10', '2024-02-01', '2024-03-15', '2024-01-20', '2024-04-01']),
    'end_date':     pd.to_datetime(['2024-06-30', '2024-05-31', '2024-09-30', '2024-07-15', '2024-10-31'])
}

departments = pd.DataFrame(departments_data)
employees   = pd.DataFrame(employees_data)
projects    = pd.DataFrame(projects_data)

print("--- Query 1: SELECT * FROM employees ---")
result_q1 = employees.copy()
print(result_q1.to_string(index=False))

print("\n--- Query 2: SELECT emp_name, job_title, salary ---")
result_q2 = employees[['emp_name', 'job_title', 'salary']]
print(result_q2.to_string(index=False))

print("\n--- Query 3: WHERE salary > 60000 ---")
result_q3 = employees.loc[employees['salary'] > 60000, ['emp_name', 'salary']]
print(result_q3.to_string(index=False))

print("\n--- Query 4: WHERE salary > 70000 AND dept_id = 1 ---")
result_q4 = employees.loc[
    (employees['salary'] > 70000) & (employees['dept_id'] == 1),
    ['emp_name', 'salary', 'job_title']
]
print(result_q4.to_string(index=False))

print("\n--- Query 5: WHERE dept_id = 2 OR dept_id = 3 ---")
result_q5 = employees.loc[
    employees['dept_id'].isin([2, 3]),
    ['emp_name', 'dept_id', 'job_title']
]
print(result_q5.to_string(index=False))

print("\n--- Query 6: ORDER BY salary DESC ---")
result_q6 = employees[['emp_name', 'salary']].sort_values('salary', ascending=False)
print(result_q6.to_string(index=False))

print("\n--- Query 7: ORDER BY salary DESC LIMIT 5 ---")
result_q7 = employees[['emp_name', 'salary']].sort_values('salary', ascending=False).head(5)
print(result_q7.to_string(index=False))

print("\n--- Query 8: COUNT(*) total employees ---")
result_q8 = pd.DataFrame({'total_employees': [len(employees)]})
print(result_q8.to_string(index=False))

print("\n--- Query 9: AVG salary ---")
result_q9 = pd.DataFrame({'avg_salary': [round(employees['salary'].mean(), 2)]})
print(result_q9.to_string(index=False))

print("\n--- Query 10: MAX and MIN salary ---")
result_q10 = pd.DataFrame({
    'max_salary': [employees['salary'].max()],
    'min_salary': [employees['salary'].min()]
})
print(result_q10.to_string(index=False))

print("\n--- Query 11: GROUP BY dept_id - count and avg salary ---")
grouped = employees.dropna(subset=['dept_id']).groupby('dept_id')
result_q11 = grouped['salary'].agg(
    emp_count='count',
    avg_salary=lambda x: round(x.mean(), 2)
).reset_index().sort_values('dept_id')
print(result_q11.to_string(index=False))

print("\n--- Query 12: HAVING AVG(salary) > 65000 ---")
result_q12 = result_q11[result_q11['avg_salary'] > 65000][['dept_id', 'avg_salary']]
print(result_q12.to_string(index=False))

print("\n--- Query 13: INNER JOIN employees + departments ---")
result_q13 = employees.merge(departments, on='dept_id', how='inner')[['emp_name', 'dept_name', 'salary']]
print(result_q13.to_string(index=False))

print("\n--- Query 14: LEFT JOIN employees + departments ---")
result_q14 = employees.merge(departments, on='dept_id', how='left')[['emp_name', 'dept_name', 'salary']]
print(result_q14.to_string(index=False))

print("\n--- Query 15: RIGHT JOIN (departments + employees) ---")
result_q15 = employees.merge(departments, on='dept_id', how='right')[['emp_name', 'dept_name', 'budget']]
print(result_q15.to_string(index=False))

print("\n--- Part B Query 1: 3-table JOIN ---")
proj_emp  = projects.merge(employees, left_on='lead_emp_id', right_on='emp_id', how='inner')
result_pb1 = proj_emp.merge(departments, on='dept_id', how='inner')[
    ['emp_name', 'dept_name', 'budget_y', 'project_name', 'budget_x']
].rename(columns={'budget_y': 'dept_budget', 'budget_x': 'project_budget'})
print(result_pb1.to_string(index=False))

print("\n--- Part B Query 2: Departments where total project budget > dept budget ---")
dept_proj = proj_emp.merge(departments, on='dept_id', how='inner')
agg = dept_proj.groupby(['dept_name', 'budget_y'])['budget_x'].sum().reset_index()
agg.columns = ['dept_name', 'dept_budget', 'total_project_budget']
result_pb2 = agg[agg['total_project_budget'] > agg['dept_budget']]
print(result_pb2.to_string(index=False))

print("\n--- Part C Q2: Employees earning above company avg with dept avg ---")
company_avg = employees['salary'].mean()
dept_avg = employees.dropna(subset=['dept_id']).groupby('dept_id')['salary'].mean().reset_index()
dept_avg.columns = ['dept_id', 'dept_avg_salary']
merged = employees.merge(departments, on='dept_id', how='inner').merge(dept_avg, on='dept_id')
result_pc2 = merged[merged['salary'] > company_avg][['emp_name', 'salary', 'dept_name', 'dept_avg_salary']]
result_pc2 = result_pc2.assign(dept_avg_salary=result_pc2['dept_avg_salary'].round(2))
print(result_pc2.to_string(index=False))
