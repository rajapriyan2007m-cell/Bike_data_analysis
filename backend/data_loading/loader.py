"""
Dataset loading and initial inspection utilities for Milestone 1.
"""

from pathlib import Path
import sys
from typing import Dict, Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd

from backend.config.settings import RAW_DATASET_PATH


def load_dataset(file_path: Path = RAW_DATASET_PATH) -> pd.DataFrame:
    """Load the bike dataset from a CSV file into a pandas DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset file not found at: {path}")

    if path.suffix.lower() != ".csv":
        raise ValueError(f"Unsupported dataset format '{path.suffix}'. Expected '.csv'.")

    return pd.read_csv(path)


def inspect_dataset(df: pd.DataFrame, file_path: Path = RAW_DATASET_PATH) -> Dict[str, Any]:
    """Collect structural, schema, sample, and statistical metadata for Milestone 1."""
    path = Path(file_path)
    numerical_cols = df.select_dtypes(include=["number"]).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=["number"]).columns.tolist()

    return {
        "file_name": path.name,
        "file_format": path.suffix.lstrip(".").upper(),
        "file_size_bytes": path.stat().st_size if path.exists() else None,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "numerical_columns": numerical_cols,
        "categorical_columns": categorical_cols,
        "null_counts": {col: int(cnt) for col, cnt in df.isna().sum().items()},
        "duplicate_rows": int(df.duplicated().sum()),
        "first_15": df.head(15),
        "last_15": df.tail(15),
        "numerical_summary": df[numerical_cols].describe().round(2),
        "categorical_summary": df[categorical_cols].describe(),
        "unique_counts": {col: int(df[col].nunique(dropna=True)) for col in df.columns},
    }


def print_dataset_overview(df: pd.DataFrame, file_path: Path = RAW_DATASET_PATH) -> Dict[str, Any]:
    """Print a complete Milestone 1 inspection summary to stdout and return metadata."""
    info = inspect_dataset(df, file_path=file_path)

    print("=== DATASET OVERVIEW ===")
    print(f"File Name       : {info['file_name']}")
    print(f"Format          : {info['file_format']}")
    print(f"File Size       : {info['file_size_bytes']} bytes")
    print(f"Shape           : {info['rows']} rows x {info['columns']} columns")
    print(f"Duplicate Rows  : {info['duplicate_rows']}")

    print("\n=== COLUMN NAMES & DATA TYPES ===")
    for idx, col in enumerate(info["column_names"], start=1):
        col_kind = "Numerical" if col in info["numerical_columns"] else "Categorical"
        print(
            f"{idx:2d}. {col:<30} dtype={info['dtypes'][col]:<10} "
            f"kind={col_kind:<12} unique={info['unique_counts'][col]:<5} nulls={info['null_counts'][col]}"
        )

    print("\n=== NUMERICAL COLUMNS ===")
    print(info["numerical_columns"])

    print("\n=== CATEGORICAL COLUMNS ===")
    print(info["categorical_columns"])

    print("\n=== FIRST 15 RECORDS ===")
    print(info["first_15"].to_string())

    print("\n=== LAST 15 RECORDS ===")
    print(info["last_15"].to_string())

    print("\n=== STATISTICAL SUMMARY (NUMERICAL) ===")
    print(info["numerical_summary"].to_string())

    print("\n=== STATISTICAL SUMMARY (CATEGORICAL) ===")
    print(info["categorical_summary"].to_string())

    return info


if __name__ == "__main__":
    dataset_df = load_dataset()
    print_dataset_overview(dataset_df)
