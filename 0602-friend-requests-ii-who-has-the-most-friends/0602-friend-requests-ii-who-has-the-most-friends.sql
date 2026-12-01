# Write your MySQL query statement below

WITH Resultant AS
(SELECT requester_id AS id FROM RequestAccepted
UNION ALL
SELECT accepter_id AS id FROM RequestAccepted) ,

Friends AS
(SELECT id, COUNT(*) as num FROM
Resultant GROUP BY id)

SELECT id , num FROM Friends 
WHERE num IN (SELECT MAX(num) FROM Friends)




