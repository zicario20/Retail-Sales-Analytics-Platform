"""Synthetic retail data generator."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def generate(rows: int = 100000, seed: int = 42, output_dir: Path = Path("data/raw")) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    np.random.seed(seed)

    stores = [
        ("ST-01", "North Center Store", "Monterrey", "Nuevo León", "North"),
        ("ST-02", "Chapultepec Store", "Guadalajara", "Jalisco", "Central"),
        ("ST-03", "Reforma Store", "Ciudad de México", "Ciudad de México", "Central"),
        ("ST-04", "Culiacan Store", "Tijuana", "Baja California", "North"),
        ("ST-05", "Frontier Store", "Chihuahua", "Chihuahua", "North"),
        ("ST-06", "Pacific Store", "Tepic", "Nayarit", "South"),
    ]
    products = [
        ("PRD-101", "Notebook Pro 14", "Electronics", "Laptop", 1450, 900),
        ("PRD-202", "Headphones ZX", "Electronics", "Audio", 299.90, 120),
        ("PRD-303", "Executive Blazer", "Apparel", "Formal", 890, 520),
        ("PRD-404", "Running Shoes", "Fitness", "Footwear", 780, 320),
        ("PRD-505", "Smartwatch Plus", "Electronics", "Wearables", 1500, 920),
        ("PRD-606", "Outdoor Jacket", "Apparel", "Casual", 320, 180),
        ("PRD-707", "Mechanical Keyboard", "Electronics", "Accessories", 780, 430),
        ("PRD-808", "Wireless Mouse", "Electronics", "Accessories", 199, 90),
        ("PRD-909", "Curved Monitor 27", "Electronics", "Display", 2300, 1300),
    ]
    channels = ["POS", "Online", "App"]

    rows_list = []
    base = pd.Timestamp("2026-01-01")
    for idx in range(1, rows + 1):
        store = stores[np.random.randint(len(stores))]
        product = products[np.random.randint(len(products))]
        quantity = np.random.randint(1, 5)
        discount = np.random.choice([0, 5, 10, 15, 20], p=[0.4, 0.2, 0.2, 0.1, 0.1])

        rows_list.append(
            {
                "order_id": f"S-{idx:06d}",
                "line_number": 1,
                "order_datetime": (base + pd.Timedelta(days=int(np.random.randint(0, 120)))).strftime("%Y-%m-%d"),
                "customer_code": f"CU-{np.random.randint(1000, 9000)}",
                "customer_name": f"Customer {np.random.randint(1, 5000)}",
                "customer_email": f"customer{np.random.randint(1, 5000)}@mail.com",
                "customer_city": store[1],
                "customer_state": store[3],
                "store_code": store[0],
                "store_name": store[1],
                "store_city": store[1].split()[1] if " " in store[1] else store[1],
                "store_state": store[3],
                "region_name": store[4],
                "country": "Mexico",
                "employee_name": f"Employee {np.random.randint(1, 50)}",
                "product_code": product[0],
                "product_name": product[1],
                "category": product[2],
                "sub_category": product[3],
                "quantity": quantity,
                "unit_price": product[4],
                "discount": discount,
                "unit_cost": product[5],
                "sales_channel": np.random.choice(channels),
            }
        )

    path = output_dir / f"synthetic_sales_{rows}.csv"
    pd.DataFrame(rows_list).to_csv(path, index=False)
    return path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=100000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path, default=Path("data/raw"))
    args = parser.parse_args()

    path = generate(args.rows, args.seed, args.output_dir)
    print(f"Generated file: {path}")


if __name__ == "__main__":
    main()
