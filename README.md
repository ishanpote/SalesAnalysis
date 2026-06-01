# Corporate Superstore Sales & Profitability Command Dashboard

## 📌 Project Overview
This repository houses an end-to-end business intelligence solution designed to translate raw transactional retail metrics into an interactive visual story. By building a dynamic executive dashboard, this project uncovers hidden performance patterns across product sub-categories, geographical locations, and continuous historical timelines. The goal is to equip stakeholders with clear, actionable insights to optimize regional pricing models, mitigate profit leakage, and streamline inventory control.

The dashboard is built entirely using the **Sample - Superstore** dataset inside Power BI, preprocessed programmatically using Python.

---

## 📊 Dashboard Architecture & Storyboard
The visual report follows a top-down narrative layout: **"Identifying Engines of Growth and Drivers of Profit Leakage"**. It maps data trends into three logical layers:

1. **The Executive Pulse (Top Row Summary Cards):** High-level metric anchors highlighting **Total Revenue**, **Net Profit**, **Units Sold**, and **Profit Margin** across all operating years. This serves as the initial executive snapshot.
2. **Strategic Operational Breakdowns:**
   * **Product Sub-Category Performance (Clustered Bar Chart):** Tracks sales volume against profitability across individual items. This isolates high-revenue lines that bleed capital due to steep logistics costs or heavy discounting.
   * **Geographic Profit Hotspots (Filled Map):** A visual geographic layout pinpointing high-performing territories and separating them from regional deficit hotspots using diverging conditional color formatting.
3. **Chronological Trends (Line Chart):** A continuous line trend tracking sales seasonality over order dates, highlighting monthly surges to support data-driven logistics and demand forecasting.

### Dashboard Performance Screenshot:
*(Run your finished Power BI dashboard, capture a screenshot, save it into this repository, and replace the placeholder image below)*
![Executive Dashboard Performance Summary](https://images.unsplash.com/photo-1551288049-bebda4e38f71?q=80&w=1000&auto=format&fit=crop)

---

## 📂 Repository File Structure
```text
├── README.md                      # Strategic documentation and storytelling insights
├── Sales_Performance_Report.pdf   # Exported static PDF snapshot of the interactive dashboard
├── superstore_data_prep.py        # Python automated data preprocessing script
└── Sample - Superstore.csv        # Source transactional dataset utilized for chart generation