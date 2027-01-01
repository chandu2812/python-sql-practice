DROP TABLE IF EXISTS campus_employees;

CREATE TABLE campus_employees (
    emp_id SERIAL PRIMARY KEY,
    emp_name VARCHAR(50),
    department VARCHAR(50),
    salary INT
);

INSERT INTO campus_employees (emp_name, department, salary) VALUES
('Arun', 'SDE', 90000),
('Priya', 'Cloud', 90000),
('Karthik', 'Data', 75000),
('Divya', 'SDE', 60000),
('Vikram', 'Cloud', 75000);

select (
	select distinct salary
	from campus_employees
	order by salary desc
	limit 1 offset 1
) as secondhighestSalary;
