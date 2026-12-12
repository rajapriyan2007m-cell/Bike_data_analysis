# Business Requirements Document (BRD)

## 1. Business Overview

The Indian two-wheeler industry is a high-volume, multi-tier market spanning commuter motorcycles, mid-capacity street/adventure bikes, and performance/cruiser motorcycles. Across manufacturers, pricing varies substantially due to factory cost structures, GST tax brackets, and registration/on-road markups, while buyers evaluate trade-offs between engine displacement (`cc`), fuel efficiency (`mileage_kmpl`), top speed (`top_speed_kmh`), overall rating (`overall_score`), and total ownership cost (`on_road_price_inr`).

This project analyzes `dataset/original_dataset/indian_bikes_dataset_1000.csv` (**1,000 records across 18 columns**, covering **8 brands** — `Bajaj`, `Hero`, `Honda`, `KTM`, `Royal Enfield`, `Suzuki`, `TVS`, `Yamaha` — and **72 models** from **2020 to 2025**) to build a reproducible Python analytics pipeline, SQLite data store, interactive web dashboard, and executive reports.

---

## 2. Target Stakeholders

| Stakeholder Group | Primary Decision Needs |
| :--- | :--- |
| **OEM Product & Pricing Teams** | Benchmark `factory_price_inr`, `ex_showroom_inr`, and `on_road_price_inr` against competing brands and evaluate customer churn risk (`buyer_behaviour`, `price_sensitivity`) under `price_increase_scenario_pct`. |
| **Dealership & Sales Strategy Teams** | Understand segment mix (`budget`, `mid`, `premium`), popular `cc` bands, and feature positioning (`speedometer_type`, `fuel_tank_liters`, `overall_score`). |
| **Market Analysts & BI Consumers** | Explore multi-dimensional pricing, tax (`gst_rate_pct`, `gst_amount_inr`), mileage, and performance trends through an interactive dashboard backed by SQLite. |

---

## 3. Core Business Requirements

| Req ID | Category | Business Requirement | Actual Dataset Columns Used |
| :--- | :--- | :--- | :--- |
| **BR-01** | Data Quality & Standardization | Validate, standardize, and clean all 1,000 bike records without unjustified deletion, storing outputs in `dataset/cleaned_dataset/` and `dataset/processed_dataset/`. | All 18 columns |
| **BR-02** | Cross-Brand Price Benchmarking | Compare average, median, and range of `factory_price_inr`, `ex_showroom_inr`, and `on_road_price_inr` across all 8 `brand` values and 72 `model` values. | `brand`, `model`, `factory_price_inr`, `ex_showroom_inr`, `on_road_price_inr` |
| **BR-03** | Market Segment Profiling | Analyze distribution, pricing, mileage, performance, and scores across `budget`, `mid`, and `premium` segments. | `segment`, `model`, `cc`, `on_road_price_inr`, `mileage_kmpl`, `overall_score` |
| **BR-04** | GST & Tax Impact Breakdown | Quantify how `gst_rate_pct` (28.0% vs. 31.0%) and `gst_amount_inr` bridge `factory_price_inr` to `ex_showroom_inr` and contribute to `on_road_price_inr`. | `cc`, `factory_price_inr`, `gst_rate_pct`, `gst_amount_inr`, `ex_showroom_inr`, `on_road_price_inr` |
| **BR-05** | Engine Capacity & Performance Analysis | Evaluate relationships between `cc`, `top_speed_kmh`, `mileage_kmpl`, `fuel_tank_liters`, `speedometer_type`, and `overall_score`. | `cc`, `top_speed_kmh`, `mileage_kmpl`, `fuel_tank_liters`, `speedometer_type`, `overall_score` |
| **BR-06** | Year-over-Year Pricing Trends | Track how bike pricing and specifications vary across manufacturing years `2020` through `2025`. | `year`, `brand`, `segment`, `ex_showroom_inr`, `on_road_price_inr` |
| **BR-07** | Buyer Behaviour & Price Sensitivity | Assess `buyer_behaviour` and `price_sensitivity` across `price_increase_scenario_pct`, brands, and segments to pinpoint switching risk. | `price_increase_scenario_pct`, `buyer_behaviour`, `price_sensitivity`, `brand`, `segment`, `on_road_price_inr` |
| **BR-08** | Database & BI Dashboard Delivery | Persist cleaned/processed data in SQLite and serve verified metrics to an interactive HTML/CSS/JavaScript + Chart.js dashboard with filters and search. | All 18 columns + SQLite tables/views |
| **BR-09** | Governance & Documentation | Produce complete functional, architectural, data flow, database design, data quality, and business insight documentation. | Pipeline outputs & verified metrics |

---

## 4. Non-Functional & Analytical Standards

- **Data Fidelity:** Every KPI, chart, SQL query, and report insight must trace directly to verified calculations on `indian_bikes_dataset_1000.csv`—never hardcoded or synthetic values.
- **Modularity & Reproducibility:** Separate Python modules (`config`, `data_loading`, `data_cleaning`, `data_preprocessing`, `data_transformation`, `exploratory_data_analysis`, `visualization`, `database`) orchestrated cleanly via `backend/main.py`.
- **Traceability:** Every analytical claim in reports and the dashboard must cite exact columns and verified outputs.
