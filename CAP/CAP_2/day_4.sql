select e.name, d.dept_name 
from employees e 
join depatment d on e.emp_id = d.emp_id
