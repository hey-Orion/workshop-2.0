all these needed code 

select 
    DISTINCT salary 
from employees 
order by salary desc 
limit 1 offset 1;

select
    d.dept_id,
    d.dept_name,
    avg(e.salary) as avg_salary
from departments d 
left join employees e on d.dept_id = e.dept_id
group by d.dept_id, d.dept_name
having count(e.emp_id) > 3;

WITH ranked_employees AS (
    select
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
select
    emp_id,
    name,
    dept_id,
    salary
from ranked_employees
where rn = 1;

select
    e.emp_id,
    e.name as employee_name,
    m.name as manager_name
from employees e 
left join employees m 
    on e.manager_id = m.emp_id;

WITH ranked_orders AS (
    select 
        order_id,
        customer_id,
        order_date,
        amount,
        row_number() over (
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
from ranked_orders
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

select
    d.dept_id,
    d.dept_name
from departments d 
left join employees e 
    on d.dept_id = e.dept_id
where e.emp_id is null;

WITH dept_averages AS (
    select
        dept_id,
        avg(salary) as avg_salary
    from employees
    group by dept_id
)
select
    e.emp_id,
    e.name,
    e.dept_id,
    e.salary,
    d.avg_salary
from employees e 
join dept_averages d 
    on e.dept_id = d.dept_id
where e.salary > d.avg_salary;

select
    customer_id,
    sum(amount) as total_in_2026
from orders 
WHERE order_date >= DATE '2026-01-01'
  AND order_date < DATE '2027-01-01'
group by customer_id
having sum(amount) > 1000;

select
    date_trunc('month', order_date) as order_month,
    sum(amount) as total_amount
from orders 
group by date_trunc('month', order_date)
group by order_month asc;


