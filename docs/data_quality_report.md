# Data Quality & Reconciliation Report

## Dataset Summary
- **Raw Dataset:** `data/raw/sales_performance_raw_data.csv` (1,218 rows, 14 columns)
- **Cleaned Dataset:** `data/cleaned/sales_performance_cleaned.csv` (1,200 rows, 18 columns)
- **Duplicate Rows Removed:** 18 exact duplicate rows
- **Remaining Nulls in Cleaned Data:** 0
- **Flagged Return / Negative-Magnitude Rows:** 19

## Cleaning Rules Applied (`python/01_data_cleaning.py`)
- **Deduplication:** Dropped exact duplicate rows using `drop_duplicates()`.
- **Date Standardization:** Parsed mixed date strings (`YYYY-MM-DD`, `DD-MM-YYYY`, `YYYY/MM/DD`) into standard `YYYY-MM-DD` format.
- **Missing Values:** Filled missing `Region` with `"Unknown"`, missing `Product_Name` with `"Unspecified Product"`, and imputed missing `Sales_Amount` / `Profit` consistently.
- **Negative Entries:** Flagged negative quantities/amounts in `Is_Return` and normalized magnitudes for KPI reconciliation.

## Reconciled KPIs (Cleaned Data)
- **Total Orders:** 1,200
- **Total Sales:** 6,613,414.35
- **Total Profit:** 1,822,355.86
- **Profit Margin %:** 27.56%
- **Average Order Value:** 5,511.18
