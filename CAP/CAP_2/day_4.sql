select e.name, d.dept_name 
from employees e 
inner join depatments d on e.dept_id = d.dept_id;

select e.name, d.dept_name
from employees e 
left join depatments d
    on e.dept_id = d.dept_id;

select e.name, d.dept_name
from employees e 
left join depatments d
    on e.dept_id = d.dept_id
where e.emp_id is null;

select d.dept_name, count(e.emp_id) as emp_count
from depatments d 
left join employees e 
    on d.dept_id = e.dept_id
group by d.dept_id, d.dept_name
order by d.dept_id;

select d.dept_name, avg(e.salary) as avg_salary
from depatments d 
left join employees e 
    on d.dept_id = e.dept_id
group by d.dept_id, d.dept_name
having avg(e.salary) > 40000;

SELECT d.dept_name, SUM(e.salary) AS total_salary
FROM departments d
INNER JOIN employees e
    ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
order by total_salary desc 
limit 2;

