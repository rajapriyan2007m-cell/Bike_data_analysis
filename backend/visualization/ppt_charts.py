"""
Generates high-resolution analytical charts from bike_market.db
for inclusion in the Bike Market Analysis PowerPoint report.
"""

from pathlib import Path
import sqlite3
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from backend.config.settings import DB_PATH, REPORTS_DIR

CHART_DIR = REPORTS_DIR / "ppt_charts"


def load_bikes_from_db() -> pd.DataFrame:
    """Load all 1,000 bike records from the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    try:
        return pd.read_sql("SELECT * FROM bikes", conn)
    finally:
        conn.close()


def generate_all_charts() -> Path:
    """Create and save publication-grade Matplotlib/Seaborn charts."""
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    df = load_bikes_from_db()

    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams["font.family"] = "DejaVu Sans"

    # 1. Brand Analysis: Count + Avg On-Road Price
    brand_df = (
        df.groupby("brand", as_index=False)
        .agg(
            total_bikes=("model", "count"),
            avg_price=("on_road_price_inr", "mean"),
            avg_mileage=("mileage_kmpl", "mean"),
        )
        .sort_values("avg_price", ascending=True)
    )

    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=200)
    axes[0].barh(brand_df["brand"], brand_df["avg_price"] / 1000.0, color="#1E3A8A")
    axes[0].set_title("Average On-Road Price by Brand (INR Thousands)", fontweight="bold", color="#0F172A")
    axes[0].set_xlabel("Avg On-Road Price (INR '000)")
    for idx, val in enumerate(brand_df["avg_price"] / 1000.0):
        axes[0].text(val + 4, idx, f"₹{val:,.1f}k", va="center", fontsize=9)
    axes[0].set_xlim(0, 365)

    brand_cnt = brand_df.sort_values("total_bikes", ascending=True)
    axes[1].barh(brand_cnt["brand"], brand_cnt["total_bikes"], color="#2563EB")
    axes[1].set_title("Model Listing Count & Avg Mileage by Brand", fontweight="bold", color="#0F172A")
    axes[1].set_xlabel("Total Records in Dataset")
    for idx, row in enumerate(brand_cnt.itertuples()):
        axes[1].text(row.total_bikes + 2, idx, f"{row.total_bikes} ({row.avg_mileage:.1f} km/l)", va="center", fontsize=9)
    axes[1].set_xlim(0, 225)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "brand_analysis.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # 2. Segment Analysis: Budget vs Mid vs Premium
    seg_order = ["budget", "mid", "premium"]
    seg_df = (
        df.groupby("segment", as_index=False)
        .agg(
            count=("model", "count"),
            avg_price=("on_road_price_inr", "mean"),
            avg_mileage=("mileage_kmpl", "mean"),
            avg_speed=("top_speed_kmh", "mean"),
            avg_score=("overall_score", "mean"),
        )
    )
    seg_df["segment"] = pd.Categorical(seg_df["segment"], categories=seg_order, ordered=True)
    seg_df = seg_df.sort_values("segment")

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.4), dpi=200)
    colors = ["#16A34A", "#2563EB", "#1E3A8A"]
    axes[0].bar(seg_df["segment"].str.title(), seg_df["avg_price"] / 1000.0, color=colors)
    axes[0].set_title("Avg On-Road Price (INR '000)", fontweight="bold")
    for i, v in enumerate(seg_df["avg_price"] / 1000.0):
        axes[0].text(i, v + 6, f"₹{v:,.1f}k", ha="center", fontsize=9, fontweight="bold")
    axes[0].set_ylim(0, 365)

    axes[1].bar(seg_df["segment"].str.title(), seg_df["avg_mileage"], color=colors)
    axes[1].set_title("Avg Mileage (km/l)", fontweight="bold")
    for i, v in enumerate(seg_df["avg_mileage"]):
        axes[1].text(i, v + 1.5, f"{v:.1f}", ha="center", fontsize=9, fontweight="bold")
    axes[1].set_ylim(0, 74)

    axes[2].bar(seg_df["segment"].str.title(), seg_df["avg_speed"], color=colors)
    axes[2].set_title("Avg Top Speed (km/h)", fontweight="bold")
    for i, v in enumerate(seg_df["avg_speed"]):
        axes[2].text(i, v + 3, f"{v:.1f}", ha="center", fontsize=9, fontweight="bold")
    axes[2].set_ylim(0, 195)

    plt.tight_layout()
    plt.savefig(CHART_DIR / "segment_analysis.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # 3. Correlation & Price vs Mileage Scatter
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.7), dpi=200)
    corr_cols = [
        "cc", "top_speed_kmh", "mileage_kmpl",
        "fuel_tank_liters", "on_road_price_inr", "overall_score"
    ]
    corr_labels = ["CC", "Top Speed", "Mileage", "Fuel Tank", "On-Road Price", "Score"]
    corr_mat = df[corr_cols].corr()
    sns.heatmap(
        corr_mat, annot=True, fmt=".2f", cmap="RdBu_r", center=0,
        xticklabels=corr_labels, yticklabels=corr_labels, ax=axes[0], cbar_kws={"shrink": 0.8}
    )
    axes[0].set_title("Key Specification & Price Correlation Matrix", fontweight="bold")

    seg_palette = {"budget": "#16A34A", "mid": "#2563EB", "premium": "#DC2626"}
    for seg_name, grp in df.groupby("segment"):
        axes[1].scatter(
            grp["mileage_kmpl"], grp["on_road_price_inr"] / 1000.0,
            alpha=0.55, s=26, label=seg_name.title(), color=seg_palette[seg_name]
        )
    axes[1].set_title("Mileage vs. On-Road Price by Segment", fontweight="bold")
    axes[1].set_xlabel("Mileage (km/l)")
    axes[1].set_ylabel("On-Road Price (INR '000)")
    axes[1].legend(title="Segment")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "correlation_gst.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # 4. Buyer Behaviour & Price Sensitivity
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6), dpi=200)
    sens_order = ["Low", "Medium", "High", "Very High"]
    sens_counts = df["price_sensitivity"].value_counts().reindex(sens_order)
    sens_colors = ["#16A34A", "#F59E0B", "#EA580C", "#DC2626"]
    axes[0].bar(sens_counts.index, sens_counts.values, color=sens_colors)
    axes[0].set_title("Price Sensitivity Distribution (n=1,000)", fontweight="bold")
    axes[0].set_ylabel("Number of Records")
    for i, v in enumerate(sens_counts.values):
        axes[0].text(i, v + 10, f"{v} ({v/10:.1f}%)", ha="center", fontsize=9, fontweight="bold")
    axes[0].set_ylim(0, 510)

    beh_counts = df["buyer_behaviour"].value_counts().sort_values(ascending=True)
    axes[1].barh(beh_counts.index, beh_counts.values, color="#1E3A8A")
    axes[1].set_title("Buyer Behaviour Under Price Increase", fontweight="bold")
    axes[1].set_xlabel("Number of Records")
    for i, v in enumerate(beh_counts.values):
        axes[1].text(v + 8, i, f"{v}", va="center", fontsize=9, fontweight="bold")
    axes[1].set_xlim(0, 520)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "sensitivity_behaviour.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # 5. Year-wise Trends & Speedometer Mix
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.5), dpi=200)
    year_df = df.groupby("year", as_index=False).agg(
        avg_price=("on_road_price_inr", "mean"),
        count=("model", "count"),
    )
    axes[0].plot(year_df["year"], year_df["avg_price"] / 1000.0, marker="o", linewidth=2.5, color="#2563EB")
    axes[0].fill_between(year_df["year"], year_df["avg_price"] / 1000.0, alpha=0.12, color="#2563EB")
    axes[0].set_title("Average On-Road Price Trend (2020–2025)", fontweight="bold")
    axes[0].set_xlabel("Model Year")
    axes[0].set_ylabel("Avg On-Road Price (INR '000)")
    axes[0].set_ylim(170, 230)
    for row in year_df.itertuples():
        axes[0].text(row.year, row.avg_price / 1000.0 + 2.5, f"₹{row.avg_price/1000:.1f}k", ha="center", fontsize=8.5)

    spd_counts = df["speedometer_type"].value_counts()
    axes[1].pie(
        spd_counts.values,
        labels=[f"{k}\n({v}, {v/10:.1f}%)" for k, v in spd_counts.items()],
        colors=["#2563EB", "#60A5FA", "#94A3B8"],
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    axes[1].set_title("Speedometer Type Distribution", fontweight="bold")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "year_trends.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    return CHART_DIR


if __name__ == "__main__":
    out = generate_all_charts()
    print("Generated PPT charts in:", out)
