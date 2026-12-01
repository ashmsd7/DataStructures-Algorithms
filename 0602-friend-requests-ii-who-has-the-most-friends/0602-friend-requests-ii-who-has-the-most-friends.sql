# Write your MySQL query statement below

WITH Resultant AS
(SELECT requester_id AS id FROM RequestAccepted
UNION ALL
SELECT accepter_id AS id FROM RequestAccepted)
SELECT id , COUNT(*) as num
FROM Resultant 
GROUP BY id
ORDER BY num DESC LIMIT 1


