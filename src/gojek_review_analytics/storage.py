from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


def ensure_parent_directory(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def save_dataframe_csv(dataframe: pd.DataFrame, path: Path) -> None:
    ensure_parent_directory(path)
    dataframe.to_csv(path, index=False)


def save_dataframe_parquet(dataframe: pd.DataFrame, path: Path) -> None:
    ensure_parent_directory(path)
    dataframe.to_parquet(path, index=False)


def save_json(payload: dict, path: Path) -> None:
    ensure_parent_directory(path)
    path.write_text(
        json.dumps(payload, ensure_ascii=True, indent=2, default=str), encoding="utf-8"
    )
