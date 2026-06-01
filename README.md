# Corporate Superstore Sales & Profitability Command Dashboard

## 📌 Project Overview
This repository houses an end-to-end business intelligence solution designed to translate raw transactional retail metrics into an interactive visual story. By building a dynamic executive dashboard, stakeholders gain actionable insights into sales performance and profitability drivers across the organization.

The dashboard is built entirely using the **Sample - Superstore** dataset inside Power BI, preprocessed programmatically using Python.

---

## 📊 Dashboard Architecture & Storyboard
The visual report follows a top-down narrative layout: **"Identifying Engines of Growth and Drivers of Profit Leakage"**. It maps data trends into three logical layers:

1. **The Executive Pulse (Top Row Summary Cards):** High-level metric anchors highlighting **Total Revenue**, **Net Profit**, **Units Sold**, and **Profit Margin** across all operating years. This serves as the KPI snapshot for executive decision-making.

2. **Strategic Operational Breakdowns:**
   * **Product Sub-Category Performance (Clustered Bar Chart):** Tracks sales volume against profitability across individual product lines. This isolates high-revenue items that may have lower margins due to operational inefficiencies.
   * **Geographic Profit Hotspots (Filled Map):** A visual geographic layout pinpointing high-performing territories and separating them from regional deficit hotspots using diverging color schemes for quick pattern recognition.

3. **Chronological Trends (Line Chart):** A continuous line trend tracking sales seasonality over order dates, highlighting monthly surges to support data-driven logistics and demand forecasting strategies.

---

## 📂 Repository File Structure
```text
├── README.md                      # Strategic documentation and storytelling insights
├── Sales_Performance_Report.pdf   # Exported static PDF snapshot of the interactive dashboard
├── superstore_data_prep.py        # Python automated data preprocessing script
└── Sample - Superstore.csv        # Source transactional dataset utilized for chart generation
```

---

## 🛠️ Technologies & Tools
- **Power BI** - Interactive dashboard visualization and data modeling
- **Python** - Data preprocessing and ETL automation
- **CSV** - Source data format for analysis

---

## 📈 Key Insights Delivered
- Revenue and profit distribution by product category
- Regional performance analysis and opportunity identification
- Seasonal trends and demand patterns
- High-margin vs. low-margin product identification

---

## 🚀 How to Use
1. Review the `Sales_Performance_Report.pdf` for a static snapshot of the dashboard
2. Examine `superstore_data_prep.py` to understand the data preprocessing pipeline
3. Analyze `Sample - Superstore.csv` for raw transactional data
4. Open the Power BI dashboard for interactive exploration and drill-down analysis
