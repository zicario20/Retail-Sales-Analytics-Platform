SELECT
    ca.year,
    ca.month,
    ROUND(SUM(s.net_revenue), 2) AS revenue,
    ROUND(SUM(s.profit_amount), 2) AS profit,
    COUNT(DISTINCT s.order_id) AS total_orders
FROM retail.sales s
JOIN retail.calendar ca ON ca.date_id = s.date_id
GROUP BY ca.year, ca.month
ORDER BY ca.year, ca.month;

