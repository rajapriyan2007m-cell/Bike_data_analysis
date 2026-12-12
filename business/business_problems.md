# Business Problems Document

## 1. Purpose

This document defines the real-world two-wheeler industry business problems addressed by this project and maps each problem directly to the verified columns available in `dataset/original_dataset/indian_bikes_dataset_1000.csv`.

---

## 2. Identified Industry Business Problems

| Problem ID | Business Problem Statement | Business Impact | Relevant Dataset Columns |
| :--- | :--- | :--- | :--- |
| **BP-01** | **Difficulty comparing bike prices across brands** | Product teams and buyers struggle to evaluate fair market positioning across 8 competing OEMs (`Bajaj`, `Hero`, `Honda`, `KTM`, `Royal Enfield`, `Suzuki`, `TVS`, `Yamaha`) and 72 models. | `brand`, `model`, `factory_price_inr`, `ex_showroom_inr`, `on_road_price_inr` |
| **BP-02** | **Lack of clarity on market segment structure** | Without segment-level aggregation (`budget`, `mid`, `premium`), inventory, pricing, and marketing strategies risk mismatching demand. | `segment`, `brand`, `model`, `on_road_price_inr`, `overall_score` |
| **BP-03** | **Difficulty identifying popular and high-value engine capacities** | Manufacturers need visibility into which `cc` ranges (spanning `97 cc` to `648 cc`) dominate model availability and pricing tiers. | `cc`, `segment`, `brand`, `model`, `on_road_price_inr` |
| **BP-04** | **Unclear trade-off between fuel mileage and price** | Cost-conscious commuters balance `mileage_kmpl` (19.40–78.40 km/l) against `on_road_price_inr` (₹64,255–₹7,15,529), making value-for-money benchmarking difficult. | `mileage_kmpl`, `on_road_price_inr`, `brand`, `segment` |
| **BP-05** | **Limited visibility into customer buying behaviour under price hikes** | Dealers and OEMs lack quantified insight into how customers react (`buyer_behaviour`: 5 categories) when prices rise (`price_increase_scenario_pct`: 1.0%–15.0%). | `buyer_behaviour`, `price_increase_scenario_pct`, `brand`, `segment` |
| **BP-06** | **Difficulty identifying price-sensitive customer segments** | Mispricing models in `High` or `Very High` `price_sensitivity` cohorts leads directly to brand switching and lost sales. | `price_sensitivity`, `buyer_behaviour`, `segment`, `brand`, `on_road_price_inr` |
| **BP-07** | **Lack of transparency from factory price to GST and on-road price** | Stakeholders cannot easily isolate manufacturing base price (`factory_price_inr`), tax burden (`gst_rate_pct` of 28.0% vs. 31.0% and `gst_amount_inr`), and showroom-to-on-road markups. | `factory_price_inr`, `gst_rate_pct`, `gst_amount_inr`, `ex_showroom_inr`, `on_road_price_inr`, `cc` |
| **BP-08** | **Difficulty evaluating performance vs. overall product score** | Comparing bikes across `top_speed_kmh`, `fuel_tank_liters`, `speedometer_type`, and `overall_score` without unified scoring views slows product benchmarking. | `top_speed_kmh`, `overall_score`, `cc`, `fuel_tank_liters`, `speedometer_type` |
| **BP-09** | **Unclear brand-wise pricing dispersion** | Some brands span multiple segments (commuter to premium), creating wide internal price spreads that mask brand positioning. | `brand`, `segment`, `on_road_price_inr`, `ex_showroom_inr` |
| **BP-10** | **Lack of visibility into year-wise price and spec shifts** | Stakeholders need to track whether `2020`–`2025` model years show price inflation, feature upgrades (`Digital` vs. `Analog` / `Semi-Digital`), or score improvements. | `year`, `on_road_price_inr`, `ex_showroom_inr`, `speedometer_type`, `overall_score` |

---

## 3. Summary of Analytical Gap

Raw tabular CSV data (`1,000` individual bike rows) does not answer multi-variable business questions on its own. Solving **BP-01 through BP-10** requires structured data validation, exploratory statistical analysis, SQLite querying, visual insight generation, and an interactive BI dashboard.
