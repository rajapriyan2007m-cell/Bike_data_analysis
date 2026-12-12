"""
Project configuration settings and centralized path definitions.
"""

from pathlib import Path

# Root project directory (project 1/)
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Dataset paths
DATASET_DIR = BASE_DIR / "dataset"
ORIGINAL_DATASET_DIR = DATASET_DIR / "original_dataset"
CLEANED_DATASET_DIR = DATASET_DIR / "cleaned_dataset"
PROCESSED_DATASET_DIR = DATASET_DIR / "processed_dataset"

RAW_DATASET_PATH = ORIGINAL_DATASET_DIR / "indian_bikes_dataset_1000.csv"
CLEANED_DATASET_PATH = CLEANED_DATASET_DIR / "indian_bikes_cleaned.csv"
PROCESSED_DATASET_PATH = PROCESSED_DATASET_DIR / "indian_bikes_processed.csv"

# Reports, frontend & database paths
REPORTS_DIR = BASE_DIR / "reports"
FRONTEND_DIR = BASE_DIR / "frontend"
DATABASE_DIR = BASE_DIR / "backend" / "database"
DB_PATH = DATABASE_DIR / "bike_market.db"
