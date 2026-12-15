# 📊 Sales Performance Dashboard

> **End-to-End Retail & E-Commerce Sales Analytics Pipeline using Python, SQL Star Schema, Streamlit & Power BI**

[![Streamlit App](https://img.shields.io/badge/Live%20App-Streamlit%20Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://sales-performance-dashboard-3dsy7pct7fchrkgyduze4m.streamlit.app/)
[![Demo Video](https://img.shields.io/badge/Demo%20Video-Google%20Drive-4285F4?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/file/d/1lqFrwoQGz23Z-5xiKrW4bipxDeDKfgnH/view?usp=drivesdk)
[![GitHub Repo](https://img.shields.io/badge/Source%20Code-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/abhishekkohli566/sales-performance-dashboard)

---

## 🔗 Quick Project Links

| Resource | Link |
| :--- | :--- |
| 🚀 **Live Deployed Dashboard (Streamlit Cloud)** | [https://sales-performance-dashboard-3dsy7pct7fchrkgyduze4m.streamlit.app/](https://sales-performance-dashboard-3dsy7pct7fchrkgyduze4m.streamlit.app/) |
| 🎥 **Project Walkthrough & Demo Video (Google Drive)** | [https://drive.google.com/file/d/1lqFrwoQGz23Z-5xiKrW4bipxDeDKfgnH/view?usp=drivesdk](https://drive.google.com/file/d/1lqFrwoQGz23Z-5xiKrW4bipxDeDKfgnH/view?usp=drivesdk) |
| 💻 **GitHub Repository** | [https://github.com/abhishekkohli566/sales-performance-dashboard](https://github.com/abhishekkohli566/sales-performance-dashboard) |

---

## 📌 Project Overview

Retail and e-commerce organizations often face fragmented transactional exports, duplicate order logs, inconsistent date formats, and missing regional or product attributes. Without a unified data pipeline, executive stakeholders encounter conflicting revenue and profit figures across spreadsheets and BI tools.

The **Sales Performance Dashboard** solves this with an end-to-end analytics workflow:
1. **Automated Data Cleaning & Validation (Python):** Ingests raw transactional records (`1,218` rows), removes exact duplicates (`18` rows), normalizes return records (`19` flagged rows), standardizes dates (`YYYY-MM-DD`), imputes missing categorical labels, and validates data integrity (`1,200` clean rows).
2. **Dimensional Star-Schema Modeling (SQL):** Organizes data into a central `fact_sales` table linked to four dimension tables (`dim_product`, `dim_location`, `dim_customer`, `dim_date`) with analytical SQL views and reconciliation checks.
3. **Interactive Cloud & Desktop BI Delivery:** Deployed live on **Streamlit Community Cloud** (`app/streamlit_app.py`) alongside a native **Power BI Desktop** data model (`powerbi/sales_dashboard.pbix`).

---

## 📈 Reconciled Key Performance Indicators (KPIs)

All financial and operational KPIs are strictly reconciled across the cleaned CSV, SQL analytical views, Streamlit web app, and Power BI dashboard:

| Performance Metric | Reconciled Value | Description |
| :--- | :---: | :--- |
| **Total Orders** | **1,200** | Unique validated transactional orders (after removing 18 exact duplicates) |
| **Total Sales** | **6,613,414.35** | Aggregated net sales revenue across all validated orders |
| **Total Profit** | **1,822,355.86** | Cumulative net profit across all regions, categories, and products |
| **Profit Margin** | **27.56%** | Overall profitability ratio (`Total Profit / Total Sales`) |
| **Average Order Value (AOV)** | **5,511.18** | Mean revenue generated per validated transaction |

---

## 💡 Key Business Insights

- **Top Revenue-Generating Products:**
  1. **Ergonomic Chair** — `954,343.95`
  2. **Smart Watch** — `938,062.35`
  3. **Air Fryer** — `902,711.10`
  4. **Mechanical Keyboard** — `609,608.65`
  5. **Mixer Grinder** — `495,283.45`
- **Category Leaders:** **Electronics** leads overall revenue (`2,650,173.60` across `441` orders), followed by **Home & Kitchen** (`1,858,570.15`), **Office Supplies** (`1,130,881.60`), and **Fashion** (`973,789.00`).
- **Regional Distribution:** **North** (`2,078,606.95`) and **South** (`1,806,123.05`) are the strongest territories, followed by **West** (`1,379,583.35`), **East** (`1,241,443.50`), and imputed **Unknown** (`107,657.50`).

---

## 🏗️ Architecture & Star Schema Design

```text
Raw CSV (1,218 rows)
   │
   ▼  [Python: pandas cleaning, deduplication, return normalization]
Cleaned CSV (1,200 rows)
   │
   ▼  [SQL Star Schema & Views]
fact_sales ──┬── dim_product
             ├── dim_location
             ├── dim_customer
             └── dim_date
   │
   ├──► Live Streamlit Web App (Deployed on Streamlit Cloud)
   └──► Power BI Desktop Model (DAX Measures & Interactive Visuals)
```

---

## 📂 Repository Structure

```text
sales-performance-dashboard/
├── app/
│   └── streamlit_app.py              # Live Streamlit web dashboard application
├── data/
│   ├── raw/
│   │   └── sales_performance_raw_data.csv
│   └── cleaned/
│       └── sales_performance_cleaned.csv
├── docs/
│   ├── problem_statement.md
│   ├── data_quality_report.md
│   ├── insights_summary.md
│   └── diagram.png                   # Star Schema ER diagram
├── powerbi/
│   └── sales_dashboard.pbix          # Power BI Desktop report & Star Schema model
├── python/
│   ├── 01_data_cleaning.py           # Automated ETL & data quality cleaning script
│   └── 02_eda_verification.py        # Exploratory verification & KPI checks
├── screenshots/                      # Streamlit & Power BI dashboard screenshots
├── sql/
│   ├── 01_ddl_schema.sql             # Star Schema DDL definitions
│   ├── 02_load_data.sql              # Dimension & fact table load scripts
│   ├── 03_analytical_queries.sql     # Window-function analytical queries
│   ├── 04_views.sql                  # Executive & regional summary views
│   └── 05_reconciliation_checks.sql  # Cross-layer reconciliation assertions
├── src/
│   ├── clean_data.py
│   └── eda_exploration.ipynb
├── tests/
│   └── test_data_quality.py          # Automated data quality & parity tests
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/abhishekkohli566/sales-performance-dashboard.git
   cd sales-performance-dashboard
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run data cleaning & automated tests:**
   ```bash
   python python/01_data_cleaning.py
   pytest tests/test_data_quality.py
   ```

4. **Launch the Streamlit dashboard:**
   ```bash
   streamlit run app/streamlit_app.py
   ```

---

## 👨‍💻 Author

**Abhishek Kohli**  
- B.Tech 2nd Year — Computer Science & Engineering (CSE), Section 12  
- **Institution:** ABES Engineering College  
- **Roll Number:** `2500320100043`  
- **GitHub:** [@abhishekkohli566](https://github.com/abhishekkohli566)