-- 04_views.sql
-- Reusable analytical views for dashboard reporting

CREATE VIEW IF NOT EXISTS vw_executive_kpis AS
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(sales_amount), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(sales_amount), 2) AS avg_order_value,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(sales_amount), 0), 2) AS profit_margin_pct
FROM fact_sales;

CREATE VIEW IF NOT EXISTS vw_regional_category_summary AS
SELECT
    l.region,
    p.category,
    d.year,
    d.month_name,
    COUNT(f.order_id) AS order_count,
    ROUND(SUM(f.sales_amount), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_location l ON f.location_key = l.location_key
JOIN dim_product p ON f.product_key = p.product_key
JOIN dim_date d ON f.order_date = d.order_date
GROUP BY l.region, p.category, d.year, d.month_name;
