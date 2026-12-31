-- SQLite queries for the supplied sales.csv (table: sales)
-- Monthly performance
SELECT substr(order_date, 1, 7) AS month,
       ROUND(SUM(revenue), 2) AS revenue, ROUND(SUM(profit), 2) AS profit,
       COUNT(*) AS orders
FROM sales GROUP BY 1 ORDER BY 1;

-- Regional performance
SELECT region, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS margin_pct
FROM sales GROUP BY region ORDER BY revenue DESC;

-- Category performance
SELECT category, SUM(quantity) AS units, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM sales GROUP BY category ORDER BY revenue DESC;
