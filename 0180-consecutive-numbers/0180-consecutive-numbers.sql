# Write your MySQL query statement below

# So here , you usea CTE to find out values one and two days before the current day and to identify the previous row i just use order by the ID column and use a LAG() function 

WITH Consecutive AS (
    SELECT id , num , 
    LAG(num) OVER(ORDER By id) AS prev_day , LAG(num,2) over(ORDER BY id) AS two_prev_day
     FROM logs)

SELECT DISTINCT num AS ConsecutiveNums
FROM Consecutive
WHERE num = prev_day AND
prev_day = two_prev_day ;






