SELECT
    st.store_code,
    st.store_name,
    st.store_state,
    r.region_name,
    ROUND(SUM(s.net_revenue), 2) AS revenue,
    ROUND(SUM(s.profit_amount), 2) AS profit
FROM retail.sales s
JOIN retail.stores st ON st.store_id = s.store_id
JOIN retail.regions r ON r.region_id = st.region_id
GROUP BY st.store_code, st.store_name, st.store_state, r.region_name
ORDER BY revenue DESC
LIMIT 10;

