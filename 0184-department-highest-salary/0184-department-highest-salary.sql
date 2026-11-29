SELECT d.name as Department, e.name as Employee, e.salary as Salary
FROM Employee e
LEFT JOIN Department d
ON e.departmentId = d.id
WHERE (e.departmentId, e.salary) IN (
    SELECT departmentId, Max(salary)
    FROM Employee
    GROUP BY departmentId 
);