#Use a Scalar subquery because if inner subquery returns Zero rows , the outer query can process it and return NULL directly

-- SELECT(None) -> returns NULL 
-- (None) -> returns empty.

SELECT(SELECT DISTINCT salary
FROM Employee
ORDER BY salary DESC
LIMIT 1 OFFSET 1)
AS 'SecondHighestSalary'