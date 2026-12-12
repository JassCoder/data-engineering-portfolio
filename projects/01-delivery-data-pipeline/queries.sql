-- Query 0: orders per area (example)
SELECT area_id, COUNT(*) AS orders
FROM orders
GROUP BY area_id
ORDER BY orders DESC;

-- Query 1: busiest pickup hours
SELECT substr(pickup_time, 1, 2) AS hour, COUNT(*) AS orders
FROM orders
GROUP BY hour
ORDER BY orders DESC;
