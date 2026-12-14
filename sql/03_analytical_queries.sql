-- 03_analytical_queries.sql
-- Core business queries: Regional summary, Top 10 products, Monthly MoM trend, Segment & Discount analysis

-- 1. Total Sales & Profit by Region
SELECT
    l.region,
    COUNT(f.order_id) AS total_orders,
    ROUND(SUM(f.sales_amount), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit,
    ROUND(SUM(f.profit) * 100.0 / NULLIF(SUM(f.sales_amount), 0), 2) AS profit_margin_pct
FROM fact_sales f
JOIN dim_location l ON f.location_key = l.location_key
GROUP BY l.region
ORDER BY total_sales DESC;

-- 2. Top 10 Products Ranked by Sales using Window Function
WITH product_summary AS (
    SELECT
        p.product_name,
        p.category,
        COUNT(f.order_id) AS orders_count,
        ROUND(SUM(f.sales_amount), 2) AS total_sales,
        ROUND(SUM(f.profit), 2) AS total_profit
    FROM fact_sales f
    JOIN dim_product p ON f.product_key = p.product_key
    GROUP BY p.product_name, p.category
)
SELECT
    RANK() OVER (ORDER BY total_sales DESC) AS sales_rank,
    product_name,
    category,
    orders_count,
    total_sales,
    total_profit
FROM product_summary
ORDER BY sales_rank
LIMIT 10;

-- 3. Monthly Sales Trend & Month-over-Month (MoM) Growth
SELECT
    d.month_name,
    COUNT(f.order_id) AS total_orders,
    ROUND(SUM(f.sales_amount), 2) AS monthly_sales,
    ROUND(SUM(f.profit), 2) AS monthly_profit,
    ROUND(
        (SUM(f.sales_amount) - LAG(SUM(f.sales_amount)) OVER (ORDER BY d.month_name)) * 100.0 /
        NULLIF(LAG(SUM(f.sales_amount)) OVER (ORDER BY d.month_name), 0),
        2
    ) AS mom_growth_pct
FROM fact_sales f
JOIN dim_date d ON f.order_date = d.order_date
GROUP BY d.month_name
ORDER BY d.month_name;

-- 4. Segment & Discount Impact Analysis
SELECT
    c.segment,
    f.discount_pct,
    COUNT(f.order_id) AS order_count,
    ROUND(SUM(f.sales_amount), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit,
    ROUND(SUM(f.profit) * 100.0 / NULLIF(SUM(f.sales_amount), 0), 2) AS profit_margin_pct
FROM fact_sales f
JOIN dim_customer c ON f.customer_id = c.customer_id
GROUP BY c.segment, f.discount_pct
ORDER BY c.segment, f.discount_pct;
