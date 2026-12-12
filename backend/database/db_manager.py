
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import sqlite3
import pandas as pd

from backend.config.settings import (
    PROCESSED_DATASET_PATH,
    DB_PATH
)


def create_database():

    print("===== SQLITE DATABASE CREATION =====")

    # Create database folder
    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Load processed dataset
    df = pd.read_csv(PROCESSED_DATASET_PATH)

    print("Dataset Loaded:", df.shape)

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    # Store dataset in SQLite table
    df.to_sql(
        "bikes",
        connection,
        if_exists="replace",
        index=False
    )

    # Check database records
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM bikes")
    total_records = cursor.fetchone()[0]

    cursor.execute("PRAGMA table_info(bikes)")
    columns = cursor.fetchall()

    print("\nDatabase:", DB_PATH)
    print("Table Name: bikes")
    print("Total Records:", total_records)
    print("Total Columns:", len(columns))

    print("\nColumn Names:")
    for column in columns:
        print(column[1])

    connection.close()

    print("\nDatabase Created Successfully!")


if __name__ == "__main__":
    create_database()
