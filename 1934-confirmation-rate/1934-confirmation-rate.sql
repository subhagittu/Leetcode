# Write your MySQL query statement below
# Write your MySQL query statement below

SELECT s.user_id, ROUND(AVG(IF(c.action = 'confirmed', 1, 0)),2) AS confirmation_rate FROM signups s left join Confirmations C on s.user_id = c.user_id group by s.user_id ;