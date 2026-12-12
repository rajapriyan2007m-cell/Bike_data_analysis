# Milestone 1: Initial Dataset Report

## 1. Dataset Overview

| Attribute | Value |
| :--- | :--- |
| **Dataset File** | `dataset/original_dataset/indian_bikes_dataset_1000.csv` |
| **File Format** | CSV (Comma-Separated Values) |
| **File Size** | 124,355 bytes |
| **Total Records (Rows)** | 1,000 |
| **Total Features (Columns)** | 18 |
| **Numerical Columns** | 12 |
| **Categorical Columns** | 6 |
| **Missing Values (Raw)** | 0 across all 18 columns |
| **Exact Duplicate Rows (Raw)** | 0 |
| **Year Coverage** | 2020 – 2025 (6 unique years) |
| **Brands Covered** | 8 (`Bajaj`, `Hero`, `Honda`, `KTM`, `Royal Enfield`, `Suzuki`, `TVS`, `Yamaha`) |
| **Models Covered** | 72 unique models |

---

## 2. Column Description & Data Dictionary

| # | Column Name | Pandas Dtype | Kind | Unique | Nulls | Description & Observed Values / Range |
| :-: | :--- | :--- | :--- | :-: | :-: | :--- |
| 1 | `brand` | `str` | Categorical | 8 | 0 | Two-wheeler manufacturer name (`Bajaj`, `Hero`, `Honda`, `KTM`, `Royal Enfield`, `Suzuki`, `TVS`, `Yamaha`; top: `Honda`, freq=170). |
| 2 | `model` | `str` | Categorical | 72 | 0 | Bike model name (72 distinct models; top: `CB200X`, freq=22). |
| 3 | `cc` | `int64` | Numerical | 32 | 0 | Engine displacement in cubic centimeters (min=97, max=648, mean=228.88, median=184.00). |
| 4 | `segment` | `str` | Categorical | 3 | 0 | Market positioning tier (`budget`, `mid`, `premium`; top: `mid`, freq=407). |
| 5 | `year` | `int64` | Numerical | 6 | 0 | Manufacturing / model year (`2020` to `2025`, mean=2022.61, median=2023.00). |
| 6 | `speedometer_type` | `str` | Categorical | 3 | 0 | Instrument cluster type (`Analog`, `Digital`, `Semi-Digital`; top: `Digital`, freq=574). |
| 7 | `top_speed_kmh` | `int64` | Numerical | 121 | 0 | Top speed in km/h (min=85, max=210, mean=135.35, median=133.00). |
| 8 | `mileage_kmpl` | `float64` | Numerical | 404 | 0 | Fuel efficiency in km/l (min=19.40, max=78.40, mean=42.84, median=40.80). |
| 9 | `fuel_tank_liters` | `float64` | Numerical | 119 | 0 | Fuel tank capacity in liters (min=8.00, max=19.90, mean=13.41, median=13.20). |
| 10 | `factory_price_inr` | `int64` | Numerical | 325 | 0 | Base factory price in INR (min=42,969, max=471,756, mean=136,817.56, median=123,828.50). |
| 11 | `gst_rate_pct` | `float64` | Numerical | 2 | 0 | Applicable GST percentage (`28.0` or `31.0`, mean=28.41). |
| 12 | `gst_amount_inr` | `int64` | Numerical | 324 | 0 | GST tax component in INR (min=12,031, max=146,244, mean=39,293.44, median=34,671.50). |
| 13 | `ex_showroom_inr` | `int64` | Numerical | 294 | 0 | Ex-showroom price in INR (min=55,000, max=618,000, mean=176,111.00, median=158,500.00). |
| 14 | `on_road_price_inr` | `int64` | Numerical | 998 | 0 | Final on-road price in INR (min=64,255, max=715,529, mean=204,327.41, median=183,537.50). |
| 15 | `overall_score` | `int64` | Numerical | 38 | 0 | Composite evaluation score (min=50, max=88, mean=70.53, median=71.00). |
| 16 | `price_increase_scenario_pct` | `float64` | Numerical | 141 | 0 | Simulated price hike percentage (min=1.00, max=15.00, mean=7.96, median=8.00). |
| 17 | `buyer_behaviour` | `str` | Categorical | 5 | 0 | Customer response under the price increase scenario (`Likely to buy`, `Might reconsider`, `Will definitely switch`, `Will likely switch brand`, `Will still buy`; top: `Will definitely switch`, freq=448). |
| 18 | `price_sensitivity` | `str` | Categorical | 4 | 0 | Price sensitivity classification (`Low`, `Medium`, `High`, `Very High`; top: `Very High`, freq=448). |

---

## 3. Numerical Statistical Summary

| Metric | `cc` | `year` | `top_speed_kmh` | `mileage_kmpl` | `fuel_tank_liters` | `factory_price_inr` | `gst_rate_pct` | `gst_amount_inr` | `ex_showroom_inr` | `on_road_price_inr` | `overall_score` | `price_increase_scenario_pct` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **mean** | 228.88 | 2022.61 | 135.35 | 42.84 | 13.41 | 136,817.56 | 28.41 | 39,293.44 | 176,111.00 | 204,327.41 | 70.53 | 7.96 |
| **std** | 122.60 | 1.69 | 28.96 | 15.20 | 3.10 | 71,624.06 | 1.03 | 21,794.30 | 93,349.64 | 106,471.01 | 6.96 | 4.06 |
| **min** | 97.00 | 2020.00 | 85.00 | 19.40 | 8.00 | 42,969.00 | 28.00 | 12,031.00 | 55,000.00 | 64,255.00 | 50.00 | 1.00 |
| **25%** | 125.00 | 2021.00 | 115.00 | 31.68 | 11.00 | 81,250.00 | 28.00 | 22,750.00 | 104,000.00 | 122,165.75 | 66.00 | 4.50 |
| **50%** | 184.00 | 2023.00 | 133.00 | 40.80 | 13.20 | 123,828.50 | 28.00 | 34,671.50 | 158,500.00 | 183,537.50 | 71.00 | 8.00 |
| **75%** | 327.25 | 2024.00 | 154.25 | 53.00 | 15.70 | 165,625.00 | 28.00 | 47,031.00 | 213,250.00 | 246,001.25 | 75.00 | 11.30 |
| **max** | 648.00 | 2025.00 | 210.00 | 78.40 | 19.90 | 471,756.00 | 31.00 | 146,244.00 | 618,000.00 | 715,529.00 | 88.00 | 15.00 |

---

## 4. Possible Business Applications

1. **Competitive Price Benchmarking**: Compare `factory_price_inr`, `ex_showroom_inr`, and `on_road_price_inr` across all 8 brands and 3 market segments (`budget`, `mid`, `premium`).
2. **Tax & Pricing Structure Analysis**: Measure the impact of `gst_rate_pct` (28% vs. 31%) and `gst_amount_inr` on final customer pricing across engine capacities.
3. **Price Elasticity & Churn Risk Modeling**: Analyze `price_increase_scenario_pct`, `buyer_behaviour`, and `price_sensitivity` to identify segments and brands most at risk of customer switching under price hikes.
4. **Product Portfolio & Spec Optimization**: Evaluate trade-offs between `cc`, `top_speed_kmh`, `mileage_kmpl`, `fuel_tank_liters`, `speedometer_type`, and `overall_score`.
5. **Dealer & Buyer Advisory Dashboard**: Power interactive filtering by brand, segment, and model year so analysts, product managers, and buyers can compare value-for-money options.
