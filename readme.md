# Sales Performance Dashboard — Project Summary

## Overview
An end-to-end retail and e-commerce sales analytics project built with **Python (`pandas`)**, **SQL (Star Schema, Analytical Queries & Views)**, and **Streamlit** (with optional Power BI support). The project cleans raw transactional data, validates data quality, reconciles financial metrics across layers, and provides interactive filtering across regions, categories, and months.

## Key Performance Indicators (Reconciled)
- **Total Orders:** 1,200
- **Total Sales:** 6,613,414.35
- **Total Profit:** 1,822,355.86
- **Profit Margin:** 27.56%
- **Average Order Value (AOV):** 5,511.18

## Data Cleaning & Quality Summary
- **Raw Dataset:** `data/raw/sales_performance_raw_data.csv` (1,218 rows, 14 columns)
- **Cleaned Dataset:** `data/cleaned/sales_performance_cleaned.csv` (1,200 rows, 18 columns)
- **Exact Duplicates Removed:** 18 duplicate rows removed
- **Return / Negative Records Flagged:** 19 records flagged via `Is_Return` and normalized for consistent KPI reconciliation
- **Date & Missing Value Standardization:** Standardized mixed date formats to `YYYY-MM-DD`, imputed missing categorical attributes (`Region`, `Product_Name`), and derived calendar columns (`Year`, `Month`, `Month_Name`)

## Key Business Highlights
- **Top Revenue Products:** *Ergonomic Chair* (954,343.95), *Smart Watch* (938,062.35), *Air Fryer* (902,711.10), *Mechanical Keyboard* (609,608.65), and *Mixer Grinder* (495,283.45) lead overall sales.
- **Category Breakdown:** *Electronics* leads with 2,650,173.60 in sales (441 orders), followed by *Home & Kitchen* (1,858,570.15), *Office Supplies* (1,130,881.60), and *Fashion* (973,789.00).
- **Regional Breakdown:** *North* (2,078,606.95) and *South* (1,806,123.05) generate the highest revenue, followed by *West* (1,379,583.35), *East* (1,241,443.50), and *Unknown* (107,657.50).

## Architecture & Deliverables
- **Data & Pipeline (`data/`, `python/`):** Raw/cleaned CSVs, `01_data_cleaning.py`, and `02_eda_verification.py`.
- **SQL Layer (`sql/`):** Star-schema DDL (`fact_sales`, `dim_product`, `dim_location`, `dim_customer`, `dim_date`), analytical queries with `RANK()` and window functions, views (`vw_executive_kpis`, `vw_regional_category_summary`), and reconciliation checks.
- **Interactive Dashboard (`app/streamlit_app.py`):** 5 KPI cards, dynamic slicers (`Region`, `Category`, `Year-Month`), monthly trend & regional charts, and Top 10 products table.
- **Documentation, Tests & Visuals (`docs/`, `tests/`, `powerbi/`, `screenshots/`):** Problem statement (`P1`), data quality report, ER schema diagram, automated checks (`test_data_quality.py`), and Power BI setup/DAX files.