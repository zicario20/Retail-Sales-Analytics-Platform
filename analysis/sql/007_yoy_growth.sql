WITH monthly AS (
    SELECT
        ca.year,
        ca.month,
        ROUND(SUM(s.net_revenue), 2) AS revenue
    FROM retail.sales s
    JOIN retail.calendar ca ON ca.date_id = s.date_id
    GROUP BY ca.year, ca.month
    ORDER BY ca.year, ca.month
),
with_lag AS (
    SELECT
        year,
        month,
        revenue,
        LAG(revenue) OVER (ORDER BY year, month) AS prev_revenue
    FROM monthly
)
SELECT
    year,
    month,
    revenue,
    prev_revenue,
    CASE
        WHEN prev_revenue IS NULL OR prev_revenue = 0 THEN NULL
        ELSE ROUND((revenue - prev_revenue) / prev_revenue * 100, 2)
    END AS mom_growth_pct
FROM with_lag;

