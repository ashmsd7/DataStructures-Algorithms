WITH DeptAverage AS(
    SELECT * ,
    DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) AS rnk
    FROM Employee
)
 SELECT d.name as Department , e.name as Employee, e.salary as Salary
 FROM DeptAverage e
 JOIN Department d
 ON e.departmentId = d.id
 WHERE rnk < 4

 /* WITH DeptAverage AS(
    SELECT * , DENSE_RANK()
    OVER (PARTITION BY departmentId ORDER BY salary DESC) AS salary_rank
    FROM Employee
)
SELECT d.name as Department, e.name as Employee, e.salary as Salary
FROM DeptAverage e
JOIN Department d
ON e.departmentId = d.id
WHERE salary_rank<4 */