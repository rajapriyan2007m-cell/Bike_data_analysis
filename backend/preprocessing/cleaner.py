"""
Dataset cleaning script for Bike Market Analysis.
Removes duplicate rows, standardizes column names, trims text values,
and writes the cleaned dataset to CLEANED_DATASET_PATH.
"""

from pathlib import Path
import sys

# Allow direct execution (e.g., `python backend/preprocessing/cleaner.py`) in VS Code
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd

from backend.config.settings import (
    RAW_DATASET_PATH,
    CLEANED_DATASET_PATH,
)


def clean_dataset() -> pd.DataFrame:
    """Load raw bike dataset, clean text/whitespace/duplicates, and save CSV."""
    df = pd.read_csv(RAW_DATASET_PATH)
    print("Original Shape:", df.shape)

    # Remove duplicate rows
    print("Duplicates:", df.duplicated().sum())
    df = df.drop_duplicates()

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Clean text values (handles pandas 3.x string/str dtypes as well as object)
    text_columns = df.select_dtypes(include=["str", "string", "object"]).columns
    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("", pd.NA)

    # Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Save cleaned dataset
    CLEANED_DATASET_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEANED_DATASET_PATH, index=False)

    print("\nFinal Shape:", df.shape)
    print("Cleaned dataset saved successfully!")
    return df


if __name__ == "__main__":
    clean_dataset()
