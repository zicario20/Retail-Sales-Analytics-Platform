# Retail Sales Analytics Platform

This is a complete analytics platform for retail with an end-to-end Python ETL pipeline, PostgreSQL database, and SQL-ready analytical layer for business dashboards.

## Project structure

- `data/raw/`: source files (CSV or Excel).
- `data/processed/`: cleaned dataset.
- `data/exports/`: quality reports and export artifacts.
- `database/schema.sql`: relational model definition.
- `etl/*`: extraction, transformation and loading pipeline.
- `analysis/sql/`: SQL KPI and reporting queries.
- `analysis/notebooks/`: exploratory notebook template.
- `powerbi/`: visualization setup instructions.
- `tests/`: transformation and extraction quality tests.

## Requirements

- Python 3.12+
- Docker / Docker Compose
- PostgreSQL 16+

## Quick start

```bash
cp .env.example .env
python -m venv .venv
.\.venv\Scripts\activate  # Windows
pip install -r requirements.txt
docker compose up --build
```

The `etl` container will run the full pipeline if input files are found under `data/raw`.

## Run manually

```bash
python etl/generate_sample_data.py --rows 50000
python etl/pipeline.py
```

## Included KPIs

- Revenue, Profit, Margin
- Average Order Value
- Monthly Growth, Average Ticket
- Top Products / Top Stores
- VIP Customers
- Product rotation

## Tech stack

Python (Pandas, NumPy), SQLAlchemy, PostgreSQL, SQL, Power BI, pytest, Ruff/Black, Docker.

