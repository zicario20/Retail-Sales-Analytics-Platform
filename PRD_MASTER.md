# PRD MASTER — Retail Sales Analytics Platform

## 1. Product objective

Build a professional retail sales analysis platform that processes sales data from multiple stores, enforces data quality, and enables business decisions based on operational KPIs.

## 2. Target users

- Business analysts.
- Operations managers.
- Product / Business Analyst Junior.

## 3. Functional scope

### Ingestion
- Load data from CSV and Excel files.
- Track provenance by source file.

### Data cleaning
- Text normalization.
- Standardization of currency and date fields.
- Duplicate removal.
- Controlled imputation of missing fields.

### ETL
- Extract, Transform, Validate, Load.
- Export cleaned output.
- JSON quality report.

### Storage
- Relational star schema in PostgreSQL.
- Fact table `sales` and dimensions `regions`, `stores`, `customers`, `products`, `calendar`.

### Analytics
- SQL queries for KPIs, trends, and ranking.

## 4. KPIs and formulas

- Revenue: `SUM(net_revenue)`.
- Profit: `SUM(profit_amount)`.
- Margin: `SUM(profit_amount)/SUM(net_revenue)`.
- Average Order Value: `SUM(net_revenue)/COUNT(DISTINCT order_id)`.
- Monthly comparative growth in SQL (MoM).

## 5. Quality and controls

- `data/exports/quality_report.json` includes validation metrics.
- Rows with invalid dates are excluded from load.
- Discount and margin constraints reduce corrupted values.

## 6. Acceptance criteria

1. End-to-end pipeline loads into PostgreSQL.
2. Relational tables are populated correctly.
3. Analytical queries execute without schema errors.
4. Reproducible deployment documentation is included.

## 7. Implementation phases

1) Project structure and PRD
2) SQL modeling
3) Modular ETL
4) Queries and KPIs
5) Tests and linting
6) Docker and BI documentation

