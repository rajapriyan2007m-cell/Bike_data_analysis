
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd

from backend.config.settings import (
    CLEANED_DATASET_PATH,
    PROCESSED_DATASET_PATH
)


def standardize_dataset():

    # 1. Load cleaned dataset
    df = pd.read_csv(CLEANED_DATASET_PATH)

    print("Before Standardization:", df.shape)

    # 2. Standardize text columns
    text_columns = df.select_dtypes(
        include=["str", "object"]
    ).columns

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()

    # 3. Standardize brand names
    df["brand"] = df["brand"].str.title()

    # 4. Standardize segment values
    df["segment"] = df["segment"].str.lower()

    # 5. Standardize speedometer type
    df["speedometer_type"] = (
        df["speedometer_type"].str.title()
    )

    # 6. Standardize buyer behaviour
    df["buyer_behaviour"] = (
        df["buyer_behaviour"].str.strip()
    )

    # 7. Standardize price sensitivity
    df["price_sensitivity"] = (
        df["price_sensitivity"].str.title()
    )

    # 8. Convert numeric columns
    numeric_columns = [
        "cc", "year", "top_speed_kmh",
        "mileage_kmpl", "fuel_tank_liters",
        "factory_price_inr", "gst_rate_pct",
        "gst_amount_inr", "ex_showroom_inr",
        "on_road_price_inr", "overall_score",
        "price_increase_scenario_pct"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # 9. Save processed dataset
    PROCESSED_DATASET_PATH.parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(PROCESSED_DATASET_PATH, index=False)

    print("After Standardization:", df.shape)
    print("\nData Types:")
    print(df.dtypes)

    print("\nStandardization Completed!")
    print("Saved:", PROCESSED_DATASET_PATH)


if __name__ == "__main__":
    standardize_dataset()
