-- 02_load_data.sql
-- Load cleaned CSV data into Star Schema tables (run via sqlite3 or Python)
-- Note: In sqlite3 CLI, enable headers/csv mode before importing staging table.

CREATE TABLE IF NOT EXISTS stg_sales_cleaned (
    order_id VARCHAR(30),
    order_date DATE,
    customer_id VARCHAR(30),
    segment VARCHAR(40),
    region VARCHAR(30),
    city VARCHAR(60),
    category VARCHAR(60),
    product_name VARCHAR(120),
    unit_price DECIMAL(12, 2),
    quantity INTEGER,
    discount_pct DECIMAL(5, 2),
    sales_amount DECIMAL(14, 2),
    profit DECIMAL(14, 2),
    payment_mode VARCHAR(40),
    is_return BOOLEAN,
    year INTEGER,
    month INTEGER,
    month_name VARCHAR(10)
);

-- Populate dimension tables
INSERT OR IGNORE INTO dim_product (product_name, category, unit_price)
SELECT DISTINCT product_name, category, unit_price
FROM stg_sales_cleaned;

INSERT OR IGNORE INTO dim_location (region, city)
SELECT DISTINCT region, city
FROM stg_sales_cleaned;

INSERT OR IGNORE INTO dim_customer (customer_id, segment, payment_mode)
SELECT DISTINCT customer_id, segment, payment_mode
FROM stg_sales_cleaned;

INSERT OR IGNORE INTO dim_date (order_date, year, month, month_name)
SELECT DISTINCT order_date, year, month, month_name
FROM stg_sales_cleaned;

-- Populate fact table
INSERT INTO fact_sales (
    order_id, order_date, customer_id, product_key, location_key,
    quantity, discount_pct, sales_amount, profit, is_return
)
SELECT
    s.order_id,
    s.order_date,
    s.customer_id,
    p.product_key,
    l.location_key,
    s.quantity,
    s.discount_pct,
    s.sales_amount,
    s.profit,
    s.is_return
FROM stg_sales_cleaned s
JOIN dim_product p
    ON s.product_name = p.product_name
   AND s.category = p.category
   AND s.unit_price = p.unit_price
JOIN dim_location l
    ON s.region = l.region
   AND s.city = l.city;
