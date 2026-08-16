# Power BI - Retail Dashboard

## Dashboard objective

Create a business dashboard with 6 pages:

1. Executive summary.
2. Sales by state/city.
3. Top products.
4. Customers and repeat rate.
5. Store performance.
6. Trend and forecast.

## Connection

- Database: PostgreSQL
- Esquema: `retail`
- Vista recomendada: `retail.v_sales_summary`

## Recommended measures

- Revenue = `SUM(net_revenue)`
- Profit = `SUM(profit_amount)`
- Margin = `DIVIDE([Profit], [Revenue])`
- Avg Order Value = `DIVIDE([Revenue], DISTINCTCOUNT(order_id))`
- YoY/MoM with date-based calculation on `date_id`.
