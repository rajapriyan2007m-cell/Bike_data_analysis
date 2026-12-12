
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd

from backend.config.settings import PROCESSED_DATASET_PATH


def validate_dataset():

    # Load processed dataset
    df = pd.read_csv(PROCESSED_DATASET_PATH)

    print("===== BIKE DATA VALIDATION =====")

    # 1. Dataset shape
    print("\nDataset Shape:", df.shape)

    # 2. Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 3. Duplicate records
    print("\nDuplicate Records:", df.duplicated().sum())

    # 4. Invalid values
    checks = {
        "cc": df["cc"] <= 0,
        "year": (df["year"] < 1900) | (df["year"] > 2026),
        "top_speed_kmh": df["top_speed_kmh"] <= 0,
        "mileage_kmpl": df["mileage_kmpl"] <= 0,
        "fuel_tank_liters": df["fuel_tank_liters"] <= 0,
        "factory_price_inr": df["factory_price_inr"] <= 0,
        "overall_score": (df["overall_score"] < 0) | (df["overall_score"] > 100),
        "gst_rate_pct": (df["gst_rate_pct"] < 0) | (df["gst_rate_pct"] > 100),
        "price_sensitivity": ~df["price_sensitivity"].isin(
    ["Low", "Medium", "High", "Very High"]
)
    }

    print("\nInvalid Values:")

    for column, condition in checks.items():
        print(f"{column}: {condition.sum()}")

    # 5. Price consistency
    expected_ex_showroom = (
        df["factory_price_inr"] + df["gst_amount_inr"]
    )

    price_mismatch = (
        expected_ex_showroom != df["ex_showroom_inr"]
    )

    print("\nEx-showroom Price Mismatch:", price_mismatch.sum())

    # 6. Final validation result
    total_invalid = sum(
        condition.sum() for condition in checks.values()
    )

    print("\n===== VALIDATION SUMMARY =====")
    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))
    print("Total Invalid Values:", total_invalid)

    if total_invalid == 0 and df.isnull().sum().sum() == 0:
        print("Dataset Validation: PASSED")
    else:
        print("Dataset Validation: NEEDS REVIEW")


if __name__ == "__main__":
    validate_dataset()
