# Project Scope Document

## 1. Project Scope Overview

This project covers the complete analytics and business intelligence lifecycle—from raw CSV ingestion (`indian_bikes_dataset_1000.csv`) through data preprocessing, exploratory data analysis, SQLite storage, interactive web dashboard delivery, technical documentation, and executive reporting.

---

## 2. In-Scope Activities

### Data & Backend Scope
- **Dataset:** `dataset/original_dataset/indian_bikes_dataset_1000.csv` (1,000 rows, 18 verified columns, years `2020`–`2025`, 8 brands, 72 models).
- **Data Cleaning & Preprocessing (Python / Pandas / NumPy):** Schema validation, null/duplicate checks, outlier inspection, categorical standardization, arithmetic validation of pricing/GST columns, and feature engineering (e.g., `cc` categories or derived markup metrics saved to `processed_dataset/`).
- **Exploratory Data Analysis & Static Visualization (Matplotlib / Seaborn):** Univariate, bivariate, correlation, brand-wise, segment-wise, tax, performance, and buyer-sensitivity analysis.
- **Database Layer (SQLite):** Relational schema design, automated loading from Python, record validation, and analytical SQL queries feeding the dashboard backend.

### Frontend & BI Dashboard Scope
- **Web Dashboard (`HTML`, `CSS`, `JavaScript`, `Chart.js`):**
  - KPI summary cards (Total Bikes, Total Brands, Average On-Road Price, Average Mileage, Average Engine Capacity)
  - Interactive Brand, Segment, and Year filters
  - Searchable, filterable bike data table
  - Interactive charts (bar, pie/doughnut, line, scatter) powered strictly by real SQLite/Python-provided data across Overview, Brand, Segment, Price, Mileage, Performance, Buyer Behaviour/Preference, and Price Sensitivity views.

### Documentation & Reporting Scope
- Business documents (`business/`), technical architecture & data-flow documentation (`documents/`), and analytical/executive reports (`reports/`).

---

## 3. Out-of-Scope Boundaries

To maintain data integrity and prevent fabricated findings, the following are explicitly **out of scope**:
- **External or Unverified Data:** No external sales volume, dealership inventory counts, regional RTO tax tables, or live OEM price scraping outside the 18 columns of `indian_bikes_dataset_1000.csv`.
- **Electric Two-Wheelers (EVs):** The dataset contains internal-combustion motorcycles (`cc` 97–648, `fuel_tank_liters`, `mileage_kmpl`); EVs are outside this dataset.
- **Production User Authentication / Multi-Tenant Cloud Hosting:** The application runs as a local/self-contained Python + SQLite + Web BI solution.
- **Unverified Predictive Forecasting Beyond Dataset Scope:** No fabricated sales forecasts or synthetic customer records.

---

## 4. Assumptions & Constraints

1. **Currency & Tax Domain:** Monetary columns (`factory_price_inr`, `gst_amount_inr`, `ex_showroom_inr`, `on_road_price_inr`) are denominated in Indian Rupees (INR), and GST rates observed (`28.0%`, `31.0%`) reflect the dataset's recorded tax structure.
2. **Column Mapping Note:** Original prompt references to `top_speed`, `mileage`, `fuel_tank`, `factory_price`, `gst_rate`, `gst_amount`, `ex_showroom_price`, `on_road_price`, `price_increase`, and `buyer_preference` map directly to the actual CSV columns `top_speed_kmh`, `mileage_kmpl`, `fuel_tank_liters`, `factory_price_inr`, `gst_rate_pct`, `gst_amount_inr`, `ex_showroom_inr`, `on_road_price_inr`, `price_increase_scenario_pct`, and `buyer_behaviour`.
3. **Record Preservation:** Valid business records will not be deleted or altered without explicit data-quality justification.
