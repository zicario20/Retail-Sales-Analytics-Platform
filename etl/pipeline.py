"""Orquestador del pipeline ETL."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from etl.config import load_config
from etl.extract import read_dataset
from etl.load import load_to_postgres
from etl.transform import clean_sales_data


def run_pipeline(raw_dir: str | None = None, raw_file: str | None = None, export_dir: str | None = None, schema_path: str | None = None, skip_load: bool = False) -> dict:
    config = load_config()

    raw_path = Path(raw_dir) if raw_dir else config.raw_dir
    export_root = Path(export_dir) if export_dir else config.exports_dir
    schema_file = Path(schema_path) if schema_path else config.schema_path

    export_root.mkdir(parents=True, exist_ok=True)
    config.processed_dir.mkdir(parents=True, exist_ok=True)

    raw = read_dataset(raw_path, raw_file=raw_file)
    cleaned, report = clean_sales_data(raw)

    processed_path = config.processed_dir / "retail_sales_cleaned.csv"
    cleaned.to_csv(processed_path, index=False)

    quality_report = {
        "total_rows": report.total_rows,
        "removed_duplicates": report.removed_duplicates,
        "invalid_dates": report.invalid_dates,
        "missing_rows": report.missing_rows,
        "numeric_fix_count": report.numeric_fix_count,
        "null_critical_columns": report.null_critical_columns,
        "processed_file": str(processed_path),
    }
    report_file = export_root / "quality_report.json"
    report_file.write_text(json.dumps(quality_report, indent=2, ensure_ascii=False), encoding="utf-8")

    result = {
        "processed_rows": int(len(cleaned)),
        "quality_report": str(report_file),
        "skip_load": skip_load,
    }

    if not skip_load:
        result["loaded"] = load_to_postgres(cleaned, config.database_url, schema_file)
    else:
        result["loaded"] = {"status": "skipped"}

    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=str, default=None)
    parser.add_argument("--raw-file", type=str, default=None)
    parser.add_argument("--export-dir", type=str, default=None)
    parser.add_argument("--schema-path", type=str, default=None)
    parser.add_argument("--skip-load", action="store_true", help="solo procesa y exporta sin conectar Postgres")
    args = parser.parse_args()

    result = run_pipeline(
        raw_dir=args.raw_dir,
        raw_file=args.raw_file,
        export_dir=args.export_dir,
        schema_path=args.schema_path,
        skip_load=args.skip_load,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

