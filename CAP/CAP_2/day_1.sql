here are the codes many of these codes are helped or code becous fo the india shift
so these are the three layers (cold, helped and code=needed diract code)

employees(emp_id, name, dept_id, salary, manager_id, hire_date)
departments(dept_id, dept_name)
orders(order_id, customer_id, order_date, amount)

SELECT e.name, d.dept_name helped 
FROM employees e
INNER JOIN departments d
  ON e.dept_id = d.dept_id;

SELECT d.dept_id, d.dept_name, e.name helped 
FROM departments d 
left JOIN employees e 
  ON d.dept_id = e.dept_id;

SELECT code 
    d.dept_id,
    d.dept_name,
    avg(e.salary) as avg_salary 
from departments d 
left join employees e on d.dept_id = e.dept_id
group by d.dept_id, d.dept_name
having count(e.emp_id) > 3;

SELECT distinct salary code 
from employees
order by salary desc 
limit 1 offset 1;

with ranked as ( code 
    SELECT
        emp_id,
        name,
        dept_id,
        salary,
        row_number() over (
            partition by dept_id
            order by salary desc, emp_id asc 
        ) as rn 
    from employees
)
SELECT 
    emp_id,
    name,
    dept_id,
    salary
from ranked
where rn = 1;

select code  this is new to me 
    e.emp_id,
    e.name as employee_name,
    m.name as manager_name
from employees e 
left join employees m on e.manager_id = m.emp_id;

with ordered_dup as ( code 
    select
        order_id,
        customer_id,
        order_date,
        amount,
        ROW_NUMBER() over (
            partition by customer_id, order_date
            order by order_id desc 
        ) as rn 
    from orders 
)
select 
    order_id,
    customer_id,
    order_date,
    amount 
from ordered_dup
where rn = 1;

select
    order_id,
    customer_id,
    order_date,
    amount,
    sum(amount) over (
        partition by customer_id
        order by order_date asc, order_id asc 
    ) as running_total
from orders; 
