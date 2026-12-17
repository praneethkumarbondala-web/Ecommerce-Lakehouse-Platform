
-- =====================================================
-- E-COMMERCE LAKEHOUSE PLATFORM
-- GOLD LAYER - BUSINESS ANALYTICS
-- PostgreSQL
-- =====================================================

-- 1. Overall Sales Metrics
SELECT
    SUM(sales_amount) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_items_sold
FROM ecom_fact_sales;


-- 2. Top 10 Products by Revenue
SELECT
    p.product_name,
    p.category,
    SUM(f.quantity) AS total_quantity,
    SUM(f.sales_amount) AS total_revenue
FROM ecom_fact_sales f
JOIN ecom_dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_name, p.category
ORDER BY total_revenue DESC
LIMIT 10;


-- 3. Top 10 Customers by Revenue
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    COUNT(DISTINCT f.order_id) AS total_orders,
    SUM(f.sales_amount) AS total_revenue
FROM ecom_fact_sales f
JOIN ecom_dim_customer c
    ON f.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY total_revenue DESC
LIMIT 10;


-- 4. Monthly Revenue Analysis
SELECT
    d.year,
    d.month,
    d.month_name,
    SUM(f.sales_amount) AS monthly_revenue,
    COUNT(DISTINCT f.order_id) AS total_orders
FROM ecom_fact_sales f
JOIN ecom_dim_date d
    ON f.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 5. Order Status Analysis
SELECT
    order_status,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales_amount) AS total_revenue
FROM ecom_fact_sales
GROUP BY order_status
ORDER BY total_orders DESC;


-- 6. Top 5 Products by Quantity Sold
SELECT
    p.product_name,
    p.category,
    SUM(f.quantity) AS total_quantity
FROM ecom_fact_sales f
JOIN ecom_dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_name, p.category
ORDER BY total_quantity DESC
LIMIT 5;
