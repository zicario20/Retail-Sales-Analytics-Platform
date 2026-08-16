"""Load transformed retail data into PostgreSQL."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text


def run_schema(database_url: str, schema_path: Path) -> None:
    engine = create_engine(database_url)
    sql = schema_path.read_text(encoding="utf-8")
    with engine.begin() as connection:
        for statement in sql.split(";"):
            stmt = statement.strip()
            if stmt:
                connection.execute(text(stmt))


def _load_dataframe(engine, table: str, frame: pd.DataFrame, schema: str = "retail") -> None:
    frame.to_sql(table, con=engine, schema=schema, if_exists="append", index=False, method="multi")


def _mapping_from_table(connection, table: str, key_field: str, key_cols: list[str], schema: str = "retail") -> dict[tuple, int]:
    select_cols = ", ".join([key_field, *key_cols])
    rows = connection.execute(text(f"SELECT {select_cols} FROM {schema}.{table}")).mappings().all()
    return {tuple(r[c] for c in key_cols): r[key_field] for r in rows}


def load_to_postgres(df: pd.DataFrame, database_url: str, schema_path: Path) -> dict[str, int]:
    engine = create_engine(database_url)
    counts: dict[str, int] = {}

    run_schema(database_url, schema_path)
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE retail.sales RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE retail.customers RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE retail.products RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE retail.stores RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE retail.regions RESTART IDENTITY CASCADE"))
        conn.execute(text("TRUNCATE TABLE retail.calendar RESTART IDENTITY CASCADE"))

        regions = df[["region_name", "country"]].drop_duplicates().reset_index(drop=True)
        _load_dataframe(conn, "regions", regions)
        regions_map = _mapping_from_table(conn, "regions", "region_id", ["region_name", "country"])
        counts["regions"] = len(regions)

        stores = df[["store_code", "store_name", "store_city", "store_state", "region_name", "country"]].drop_duplicates().reset_index(drop=True)
        stores["region_id"] = stores.apply(lambda row: regions_map[(row["region_name"], row["country"])], axis=1)
        stores = stores[["store_code", "store_name", "store_city", "store_state", "region_id"]]
        _load_dataframe(conn, "stores", stores)
        stores_map = _mapping_from_table(conn, "stores", "store_id", ["store_code"])
        counts["stores"] = len(stores)

        customers = df[["customer_code", "customer_name", "customer_email", "customer_city", "customer_state", "signup_date"]].drop_duplicates().reset_index(drop=True)
        _load_dataframe(conn, "customers", customers)
        customer_map = _mapping_from_table(conn, "customers", "customer_id", ["customer_code"])
        counts["customers"] = len(customers)

        products = df[["product_code", "product_name", "category", "sub_category", "unit_cost"]].drop_duplicates().reset_index(drop=True).copy()
        products["list_price"] = products["unit_cost"]
        _load_dataframe(conn, "products", products[["product_code", "product_name", "category", "sub_category", "list_price", "unit_cost"]])
        product_map = _mapping_from_table(conn, "products", "product_id", ["product_code"])
        counts["products"] = len(products)

        calendar = pd.DataFrame({"date_id": pd.to_datetime(df["order_datetime"]).dt.date}).drop_duplicates().reset_index(drop=True)
        calendar["year"] = pd.to_datetime(calendar["date_id"]).dt.year
        calendar["month"] = pd.to_datetime(calendar["date_id"]).dt.month
        calendar["quarter"] = pd.to_datetime(calendar["date_id"]).dt.quarter
        calendar["day_of_week"] = pd.to_datetime(calendar["date_id"]).dt.day_name()
        calendar["is_weekend"] = pd.to_datetime(calendar["date_id"]).dt.dayofweek >= 5
        _load_dataframe(conn, "calendar", calendar)
        counts["calendar"] = len(calendar)

        sales_df = df.copy()
        sales_df["customer_id"] = sales_df["customer_code"].map(lambda c: customer_map[(c,)])
        sales_df["product_id"] = sales_df["product_code"].map(lambda p: product_map[(p,)])
        sales_df["store_id"] = sales_df["store_code"].map(lambda s: stores_map[(s,)])
        sales_df["date_id"] = pd.to_datetime(sales_df["order_datetime"]).dt.date
        sales_df["sales_channel"] = sales_df.get("sales_channel", "POS").fillna("POS")

        sales_cols = [
            "order_id",
            "line_number",
            "order_datetime",
            "customer_id",
            "product_id",
            "store_id",
            "date_id",
            "quantity",
            "unit_price",
            "unit_cost",
            "discount",
            "gross_revenue",
            "discount_amount",
            "net_revenue",
            "cost_amount",
            "profit_amount",
            "profit_margin_pct",
            "sales_channel",
        ]
        _load_dataframe(conn, "sales", sales_df[sales_cols])
        counts["sales"] = len(sales_df)
        counts["total_rows"] = len(sales_df)

    return counts
