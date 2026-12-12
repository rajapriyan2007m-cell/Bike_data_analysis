# Business Objectives Document

## 1. Primary Project Objective

To build an end-to-end **Bike Market Analysis and Business Intelligence Dashboard** using Python, SQLite, and interactive web technologies (`HTML`, `CSS`, `JavaScript`, `Chart.js`) that transforms `indian_bikes_dataset_1000.csv` into actionable pricing, product-spec, segment, and customer-sensitivity insights.

---

## 2. Specific Business Objectives

| Obj ID | Objective | Linked Business Problems | Measurable Deliverable |
| :--- | :--- | :--- | :--- |
| **BO-01** | **Establish Trusted, Standardized Bike Data** | BP-01, BP-07 | Validate all 1,000 records, verify arithmetic consistency (`factory_price_inr` + `gst_amount_inr` vs. `ex_showroom_inr` and `on_road_price_inr`), check outliers, and save cleaned/processed datasets with a Data Quality Report. |
| **BO-02** | **Benchmark Brand & Segment Pricing** | BP-01, BP-02, BP-09 | Compute brand-wise and segment-wise (`budget`, `mid`, `premium`) pricing metrics and publish comparative EDA charts and tables. |
| **BO-03** | **Quantify GST & Cost-Component Breakdown** | BP-07 | Measure the exact share of `factory_price_inr`, `gst_amount_inr` (at `28.0%` and `31.0%`), and post-showroom on-road additions across `cc` categories. |
| **BO-04** | **Analyze Performance, Efficiency & Value Trade-offs** | BP-03, BP-04, BP-08 | Evaluate statistical correlations across `cc`, `top_speed_kmh`, `mileage_kmpl`, `fuel_tank_liters`, `overall_score`, and `on_road_price_inr`. |
| **BO-05** | **Measure Price Hike Risk & Buyer Sensitivity** | BP-05, BP-06 | Profile `buyer_behaviour` and `price_sensitivity` across `price_increase_scenario_pct`, segments, and brands to highlight churn-vulnerable tiers. |
| **BO-06** | **Track Model-Year Trends (2020–2025)** | BP-10 | Analyze year-by-year shifts in `on_road_price_inr`, `overall_score`, and `speedometer_type` adoption. |
| **BO-07** | **Deploy SQLite-Backed Interactive BI Dashboard** | BP-01 to BP-10 | Load cleaned data into SQLite, expose real queried data to the frontend via a Python data provider, and deliver KPI cards, charts, filters (`brand`, `segment`, `year`), search, and data tables. |

---

## 3. Expected Business Outcomes

1. **Data-Driven Pricing Decisions:** Clear visibility into brand positioning, GST impact, and segment price ceilings before adjusting retail prices.
2. **Reduced Customer Churn Risk:** Identification of the exact price-increase thresholds and segments where buyers shift toward `"Will definitely switch"` or `"Will likely switch brand"`.
3. **Portfolio & Value Optimization:** Quantitative identification of models/brands delivering strong `mileage_kmpl`, `top_speed_kmh`, and `overall_score` per rupee of `on_road_price_inr`.
4. **Self-Service Executive Reporting:** A documented, SQLite-backed interactive web dashboard plus executive reports replacing ad-hoc spreadsheet lookups.
