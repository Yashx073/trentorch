SELECT region, SUM(amount) AS Total_revenue
FROM sales
GROUP BY region
