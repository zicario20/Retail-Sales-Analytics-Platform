SELECT
    SUM(s.net_revenue) AS revenue,
    SUM(s.profit_amount) AS profit,
    CASE WHEN SUM(s.net_revenue) = 0 THEN 0 ELSE ROUND(SUM(s.profit_amount) / SUM(s.net_revenue) * 100, 2) END AS margin_pct,
    ROUND(SUM(s.net_revenue) / NULLIF(COUNT(DISTINCT s.order_id), 0), 2) AS average_order_value,
    SUM(s.quantity) AS units_sold,
    COUNT(DISTINCT s.order_id) AS orders_count
FROM retail.sales s;

