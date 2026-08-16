SELECT
    p.product_code,
    p.product_name,
    p.category,
    SUM(s.quantity) AS units_sold,
    ROUND(SUM(s.net_revenue), 2) AS revenue,
    ROUND(SUM(s.profit_amount), 2) AS profit,
    ROUND(AVG(s.profit_margin_pct), 2) AS avg_margin_pct
FROM retail.sales s
JOIN retail.products p ON p.product_id = s.product_id
GROUP BY p.product_code, p.product_name, p.category
ORDER BY revenue DESC
LIMIT 10;

