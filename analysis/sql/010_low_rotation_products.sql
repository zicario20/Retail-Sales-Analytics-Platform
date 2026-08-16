SELECT
    p.product_code,
    p.product_name,
    p.sub_category,
    COALESCE(COUNT(s.sale_id), 0) AS sold_lines_last_120d
FROM retail.products p
LEFT JOIN retail.sales s ON s.product_id = p.product_id
LEFT JOIN retail.calendar c ON c.date_id = s.date_id
WHERE c.date_id IS NULL OR c.date_id >= CURRENT_DATE - INTERVAL '120 days'
GROUP BY p.product_code, p.product_name, p.sub_category
HAVING COUNT(s.sale_id) <= 3
ORDER BY sold_lines_last_120d ASC, p.product_name;

