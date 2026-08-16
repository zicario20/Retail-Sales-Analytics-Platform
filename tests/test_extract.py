from __future__ import annotations

import pandas as pd
from pathlib import Path

from etl.extract import discover_raw_files, read_dataset


def test_discover_and_read_dataset_csv(tmp_path: Path):
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    pd.DataFrame({"a": [1]}).to_csv(raw_dir / "sample.csv", index=False)

    files = discover_raw_files(raw_dir)
    assert any("sample.csv" in str(file) for file in files)

    df = read_dataset(raw_dir)
    assert not df.empty
    assert df.shape[0] == 1

