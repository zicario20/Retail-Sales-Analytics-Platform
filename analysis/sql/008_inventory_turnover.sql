SELECT
    p.product_code,
    p.product_name,
    p.category,
    COALESCE(SUM(s.quantity), 0) AS units_sold_last_90d
FROM retail.products p
LEFT JOIN retail.sales s ON s.product_id = p.product_id
LEFT JOIN retail.calendar c ON c.date_id = s.date_id
WHERE c.date_id IS NULL OR c.date_id >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY p.product_code, p.product_name, p.category
ORDER BY units_sold_last_90d ASC;

