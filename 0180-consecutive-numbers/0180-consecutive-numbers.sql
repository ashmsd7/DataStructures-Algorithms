# Write your MySQL query statement below

# So here , you usea CTE to find out values one and two days before the current day and to identify the previous row i just use order by the ID column and use a LAG() function 

#The second approach is to use the lead function and find out next values using current num. Same syntax as lag just reversed logic

WITH Consecutive AS (
    SELECT id , num , 
    LEAD(num) OVER(ORDER BY id) AS next_day , LEAD(num,2) OVER(ORDER BY id) AS day_after_next
    FROM Logs
)

SELECT DISTINCT num AS ConsecutiveNums
FROM Consecutive
WHERE num = next_day
AND next_day = day_after_next;






