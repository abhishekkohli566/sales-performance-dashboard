-- 01_ddl_schema.sql
-- Star Schema Tables for Sales Performance Dashboard (SQLite / ANSI SQL)

CREATE TABLE IF NOT EXISTS dim_product (
    product_key INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name VARCHAR(120) NOT NULL,
    category VARCHAR(60) NOT NULL,
    unit_price DECIMAL(12, 2) NOT NULL,
    UNIQUE (product_name, category, unit_price)
);

CREATE TABLE IF NOT EXISTS dim_location (
    location_key INTEGER PRIMARY KEY AUTOINCREMENT,
    region VARCHAR(30) NOT NULL,
    city VARCHAR(60) NOT NULL,
    UNIQUE (region, city)
);

CREATE TABLE IF NOT EXISTS dim_customer (
    customer_id VARCHAR(30) PRIMARY KEY,
    segment VARCHAR(40) NOT NULL,
    payment_mode VARCHAR(40) NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_date (
    order_date DATE PRIMARY KEY,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    month_name VARCHAR(10) NOT NULL
);

CREATE TABLE IF NOT EXISTS fact_sales (
    sales_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id VARCHAR(30) NOT NULL,
    order_date DATE NOT NULL,
    customer_id VARCHAR(30) NOT NULL,
    product_key INTEGER NOT NULL,
    location_key INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    discount_pct DECIMAL(5, 2) NOT NULL,
    sales_amount DECIMAL(14, 2) NOT NULL,
    profit DECIMAL(14, 2) NOT NULL,
    is_return BOOLEAN NOT NULL DEFAULT 0,
    FOREIGN KEY (order_date) REFERENCES dim_date(order_date),
    FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id),
    FOREIGN KEY (product_key) REFERENCES dim_product(product_key),
    FOREIGN KEY (location_key) REFERENCES dim_location(location_key)
);
