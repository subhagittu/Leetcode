# Write your MySQL query statement below

SELECT *, case when X+Y>Z AND Y+Z>X AND X+Z>Y then "Yes" else "No" end as triangle from triangle ;