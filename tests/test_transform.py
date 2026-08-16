from __future__ import annotations

import pandas as pd

from etl.transform import clean_sales_data


def test_transform_currency_and_duplicates():
    raw = pd.DataFrame(
        {
            "order_id": ["S1", "S1", "S2"],
            "line_number": [1, 1, 1],
            "order_datetime": ["2026-01-01", "2026-01-01", "2026-01-02"],
            "customer_code": ["C1", "C1", "C2"],
            "customer_name": ["Ana", "Ana", "Luis"],
            "customer_email": ["a@e.com", "a@e.com", "l@e.com"],
            "customer_city": ["Mty", "Mty", "Gdl"],
            "customer_state": ["NLE", "NLE", "JAL"],
            "store_code": ["ST-1", "ST-1", "ST-2"],
            "store_name": ["Store A", "Store A", "Store B"],
            "store_city": ["Monterrey", "Monterrey", "Guadalajara"],
            "store_state": ["NLE", "NLE", "JAL"],
            "region_name": ["Norte", "Norte", "Centro"],
            "country": ["MX", "MX", "MX"],
            "employee_name": ["E1", "E1", "E2"],
            "product_code": ["P1", "P1", "P2"],
            "product_name": ["Prod A", "Prod A", "Prod B"],
            "category": ["Electronica", "Electronica", "Ropa"],
            "sub_category": ["Laptop", "Laptop", "Jacket"],
            "quantity": [2, 2, 1],
            "unit_price": ["$1,200.00", "1,200.00", 560],
            "discount": [10, 10, 5],
            "unit_cost": [900, 900, 300],
            "sales_channel": ["POS", "POS", "Online"],
        }
    )

    cleaned, report = clean_sales_data(raw)
    assert len(cleaned) == 2
    assert report.total_rows == 3
    assert report.removed_duplicates == 1
    assert set(cleaned.columns) >= {"gross_revenue", "discount_amount", "profit_amount"}
