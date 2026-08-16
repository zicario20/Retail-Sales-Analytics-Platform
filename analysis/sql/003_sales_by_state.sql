SELECT
    st.store_state AS state,
    SUM(s.net_revenue) AS revenue,
    SUM(s.profit_amount) AS profit,
    SUM(s.quantity) AS units_sold,
    COUNT(DISTINCT s.order_id) AS orders
FROM retail.sales s
JOIN retail.stores st ON st.store_id = s.store_id
GROUP BY st.store_state
ORDER BY revenue DESC;

