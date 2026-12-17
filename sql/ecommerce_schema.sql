
-- E-COMMERCE GOLD LAYER SCHEMA

CREATE TABLE IF NOT EXISTS ecom_dim_customer (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(150),
    email VARCHAR(150),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS ecom_dim_product (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(150),
    category VARCHAR(100),
    brand VARCHAR(100),
    unit_price NUMERIC(12,2)
);

CREATE TABLE IF NOT EXISTS ecom_dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE,
    year INTEGER,
    month INTEGER,
    month_name VARCHAR(20),
    quarter VARCHAR(2),
    day INTEGER
);

CREATE TABLE IF NOT EXISTS ecom_fact_sales (
    order_item_id VARCHAR(20) PRIMARY KEY,
    order_id VARCHAR(20),
    customer_id VARCHAR(20) REFERENCES ecom_dim_customer(customer_id),
    product_id VARCHAR(20) REFERENCES ecom_dim_product(product_id),
    date_key INTEGER REFERENCES ecom_dim_date(date_key),
    order_status VARCHAR(30),
    payment_method VARCHAR(50),
    quantity INTEGER,
    unit_price NUMERIC(12,2),
    discount_amount NUMERIC(12,2),
    sales_amount NUMERIC(12,2)
);
