# P1 — Problem Statement, Objectives & Business Questions

## Problem Statement
Retail and e-commerce leadership currently lacks a unified, accurate view of sales revenue, profit margins, and regional demand because raw transactional data contains duplicate records, missing attributes, inconsistent date formats, and unflagged negative return entries. Without an automated data-cleaning pipeline and standardized analytical model, business teams cannot reliably track monthly sales trends, evaluate product category performance, or identify high-value customer segments. This project builds an end-to-end **Sales Performance Dashboard** combining Python data cleaning, relational SQL querying, and interactive visual reporting to reconcile raw records and deliver actionable KPIs across regions, categories, and time periods.

## 4 Measurable Objectives
1. **Data Quality & Reconciliation:** Clean and validate 100% of raw sales records (`data/raw/sales_performance_raw_data.csv`) by removing duplicate rows, standardizing date formats (`YYYY-MM-DD`), handling missing/negative entries, and reconciling total sales across CSV, SQL, and the dashboard within **0.1% variance**.
2. **Product & Revenue Ranking:** Accurately compute and rank the **Top 10 revenue-generating products** and profit margins across all categories (`Electronics`, `Home & Kitchen`, `Fashion`, `Office Supplies`).
3. **Interactive KPI & Slicer Coverage:** Build and deploy an interactive dashboard featuring at least **5 core KPI cards** (Total Sales, Total Profit, Profit Margin %, Total Orders, Average Order Value) and at least **3 dynamic slicers** (`Region`, `Category`, `Year-Month`).
4. **Automated Verification & Documentation:** Pass all automated data-quality checks in `tests/test_data_quality.py` and document schema, data quality, and business insights in `docs/`.

## 5 Business Questions
1. How do total sales revenue, profit, and order volume trend month-over-month across 2025 and 2026?
2. Which **Top 10 products** and product categories generate the highest sales revenue and profit?
3. How do sales and profitability compare across regions (`North`, `South`, `East`, `West`, `Unknown`) and cities?
4. How do customer segments (`Consumer`, `Corporate`, `Small Business`) and discount tiers impact revenue and profit margins?
5. How many records had data quality anomalies (duplicates, missing values, negative amounts/returns, mixed date formats), and how were they resolved?
