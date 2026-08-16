"""Central pipeline configuration."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class ETLConfig:
    raw_dir: Path
    processed_dir: Path
    exports_dir: Path
    schema_path: Path
    database_url: str
    chunk_size: int


def load_config(env_path: str | None = None) -> ETLConfig:
    if env_path:
        load_dotenv(env_path)
    else:
        load_dotenv()

    project_root = Path(__file__).resolve().parents[1]

    return ETLConfig(
        raw_dir=Path(os.getenv("RAW_DIR", project_root / "data" / "raw")),
        processed_dir=Path(os.getenv("PROCESSED_DIR", project_root / "data" / "processed")),
        exports_dir=Path(os.getenv("EXPORTS_DIR", project_root / "data" / "exports")),
        schema_path=Path(os.getenv("SCHEMA_PATH", project_root / "database" / "schema.sql")),
        database_url=os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg2://retail_user:retail_pass@localhost:5432/retail_sales",
        ),
        chunk_size=int(os.getenv("CHUNK_SIZE", "1000")),
    )
