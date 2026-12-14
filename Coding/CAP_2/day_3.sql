employees(emp_id, name, dept_id, salary, manager_id, hire_date)

select * from employees;

select name, salary
from employees;

select name, salary
from employees
where salary > 50000;

select name, salary
from employees
where salary > 40000 and dept_id = 2;

select * from employees
order by salary desc;

select name, salary, emp_id
from employees
order by salary desc 
limit 3;

select name
from employees
where name like 'A%'; 

select count(emp_id) as total_emp 
from employees;

select avg(salary) as avg_salary
from employees;

select dept_id, count(*) as employees_count 
from employees
group by dept_id;

select dept_id, max(salary) as high_salary
from employees
group by dept_id;

select
    dept_id,
    count(*) as employees_count
from employees
group by dept_id
having count(*) > 2;