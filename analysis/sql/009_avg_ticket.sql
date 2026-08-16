SELECT
    DATE_TRUNC('month', s.order_datetime) AS month,
    ROUND(SUM(s.net_revenue) / NULLIF(COUNT(DISTINCT s.order_id), 0), 2) AS avg_ticket
FROM retail.sales s
GROUP BY 1
ORDER BY 1;

