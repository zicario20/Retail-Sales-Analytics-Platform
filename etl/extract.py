"""Raw file extraction layer."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd


SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


def discover_raw_files(raw_dir: Path) -> list[Path]:
    if not raw_dir.exists():
        raise FileNotFoundError(f"RAW directory does not exist: {raw_dir}")
    files: list[Path] = []
    for ext in SUPPORTED_EXTENSIONS:
        files.extend(sorted(raw_dir.glob(f"*{ext}")))
    return files


def read_file(file_path: Path) -> pd.DataFrame:
    if file_path.suffix.lower() == ".csv":
        return pd.read_csv(file_path)
    if file_path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(file_path)
    raise ValueError(f"Unsupported file type: {file_path.suffix}")


def read_dataset(raw_dir: Path, raw_file: str | None = None, files: Iterable[Path] | None = None) -> pd.DataFrame:
    if files is None:
        if raw_file is not None:
            files = [Path(raw_file)]
        else:
            files = discover_raw_files(raw_dir)

    frames: list[pd.DataFrame] = []
    for file in files:
        frame = read_file(Path(file))
        frame["__source_file"] = str(file)
        frames.append(frame)
    if not frames:
        raise FileNotFoundError("No input source files found in data/raw.")
    return pd.concat(frames, ignore_index=True)
