WITH customer_rank AS (
    SELECT
        c.customer_code,
        c.customer_name,
        COUNT(DISTINCT s.order_id) AS total_orders,
        ROUND(SUM(s.net_revenue), 2) AS revenue,
        ROUND(SUM(s.profit_amount), 2) AS profit,
        RANK() OVER (ORDER BY SUM(s.net_revenue) DESC) AS rnk
    FROM retail.sales s
    JOIN retail.customers c ON c.customer_id = s.customer_id
    GROUP BY c.customer_code, c.customer_name
)
SELECT *
FROM customer_rank
WHERE rnk <= 10
ORDER BY rnk;

