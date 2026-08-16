"""Transformations and quality rules for retail sales."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = [
    "order_id",
    "line_number",
    "order_datetime",
    "customer_code",
    "customer_name",
    "store_code",
    "store_name",
    "store_city",
    "store_state",
    "region_name",
    "country",
    "product_code",
    "product_name",
    "category",
    "quantity",
    "unit_price",
    "discount",
    "unit_cost",
]


@dataclass
class ValidationReport:
    total_rows: int
    removed_duplicates: int
    invalid_dates: int
    missing_rows: int
    numeric_fix_count: int
    null_critical_columns: list[str]


def _coalesce_text(value: Any) -> str | None:
    if pd.isna(value):
        return None
    text = str(value).strip()
    return text if text else None


def _normalize_currency(value: Any) -> float:
    if pd.isna(value):
        return np.nan
    if isinstance(value, (int, float, np.integer, np.floating)):
        return float(value)
    cleaned = str(value).replace("$", "").replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return np.nan


def _safe_int(value: Any) -> int | None:
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def clean_sales_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, ValidationReport]:
    if raw.empty:
        raise ValueError("Dataset is empty.")

    missing = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = raw.copy()

    # Critical text columns
    text_cols = [
        "order_id",
        "customer_code",
        "customer_name",
        "customer_email",
        "customer_city",
        "customer_state",
        "store_code",
        "store_name",
        "store_city",
        "store_state",
        "region_name",
        "country",
        "employee_name",
        "product_code",
        "product_name",
        "category",
        "sub_category",
        "sales_channel",
    ]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].apply(_coalesce_text).fillna("Not specified")
            if col not in {"order_id", "customer_code", "product_code", "store_code"}:
                df[col] = df[col].str.title()

    # Convert numeric values and dates
    before_len = len(df)
    df["order_datetime"] = pd.to_datetime(df["order_datetime"], errors="coerce")
    invalid_dates = int(df["order_datetime"].isna().sum())
    df["line_number"] = df["line_number"].apply(_safe_int)
    df["quantity"] = df["quantity"].apply(_safe_int)
    df["unit_price"] = df["unit_price"].apply(_normalize_currency)
    df["discount"] = df["discount"].apply(_normalize_currency)
    df["unit_cost"] = df["unit_cost"].apply(_normalize_currency)

    # Drop rows missing critical fields
    critical_required = ["order_datetime", "order_id", "customer_code", "store_code", "product_code", "quantity", "unit_price", "unit_cost"]
    after_required = df.dropna(subset=critical_required)
    missing_rows = len(df) - len(after_required)
    df = after_required.copy()

    # Fix critical numeric nulls using per-field medians
    for field in ["quantity", "unit_price", "discount", "unit_cost"]:
        before = df[field].isna().sum()
        if before > 0:
            median = float(df[field].median()) if df[field].notna().any() else 0.0
            df[field] = df[field].fillna(median)

    # Data quality filters
    invalid = (
        (df["quantity"] <= 0)
        | (df["unit_price"] < 0)
        | (df["unit_cost"] < 0)
        | (df["discount"] < 0)
        | (df["discount"] > 100)
    )
    numeric_fix_count = int(df[["quantity", "unit_price", "unit_cost", "discount"]].isna().sum().sum())

    # Defensive fixes and correction bookkeeping
    df.loc[df["quantity"] <= 0, "quantity"] = 1
    df.loc[df["unit_price"] < 0, "unit_price"] = 0
    df.loc[df["unit_cost"] < 0, "unit_cost"] = 0
    df.loc[df["discount"] < 0, "discount"] = 0
    df.loc[df["discount"] > 100, "discount"] = 100

    # Deduplication
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["order_id", "line_number", "product_code"]).reset_index(drop=True)
    removed_duplicates = before_dedup - len(df)

    # Derived metrics
    df["gross_revenue"] = (df["quantity"] * df["unit_price"]).round(2)
    df["discount_amount"] = (df["gross_revenue"] * (df["discount"] / 100.0)).round(2)
    df["net_revenue"] = (df["gross_revenue"] - df["discount_amount"]).round(2)
    df["cost_amount"] = (df["quantity"] * df["unit_cost"]).round(2)
    df["profit_amount"] = (df["net_revenue"] - df["cost_amount"]).round(2)
    df["profit_margin_pct"] = np.where(
        df["net_revenue"] != 0,
        ((df["profit_amount"] / df["net_revenue"]) * 100).round(2),
        0.0,
    )

    if "signup_date" in df.columns:
        df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce").dt.date
    else:
        df["signup_date"] = pd.NaT

    df["line_number"] = df["line_number"].fillna(1).astype(int)
    df["order_datetime"] = pd.to_datetime(df["order_datetime"]).dt.tz_localize(None)

    report = ValidationReport(
        total_rows=before_len,
        removed_duplicates=removed_duplicates,
        invalid_dates=invalid_dates,
        missing_rows=missing_rows + int(invalid.sum()),
        numeric_fix_count=numeric_fix_count,
        null_critical_columns=[c for c in REQUIRED_COLUMNS if df[c].isna().any()],
    )
    return df, report
