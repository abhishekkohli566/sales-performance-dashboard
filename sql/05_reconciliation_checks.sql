-- 05_reconciliation_checks.sql
-- Data reconciliation & quality verification queries

-- 1. Total row count and sales reconciliation against cleaned dataset
SELECT
    COUNT(*) AS fact_row_count,
    ROUND(SUM(sales_amount), 2) AS fact_total_sales,
    ROUND(SUM(profit), 2) AS fact_total_profit
FROM fact_sales;

-- 2. Check for NULL values in critical fact columns
SELECT
    SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END) AS null_order_id,
    SUM(CASE WHEN order_date IS NULL THEN 1 ELSE 0 END) AS null_order_date,
    SUM(CASE WHEN sales_amount IS NULL THEN 1 ELSE 0 END) AS null_sales_amount,
    SUM(CASE WHEN profit IS NULL THEN 1 ELSE 0 END) AS null_profit
FROM fact_sales;

-- 3. Check for non-positive / invalid quantities or sales amounts
SELECT
    SUM(CASE WHEN quantity <= 0 THEN 1 ELSE 0 END) AS invalid_quantity_rows,
    SUM(CASE WHEN sales_amount < 0 THEN 1 ELSE 0 END) AS negative_sales_rows
FROM fact_sales;

-- 4. Return vs Non-Return order breakdown
SELECT
    is_return,
    COUNT(*) AS order_count,
    ROUND(SUM(sales_amount), 2) AS total_sales
FROM fact_sales
GROUP BY is_return;
