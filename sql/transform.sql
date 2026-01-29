/* =========================
   LOAD DIMENSION TABLES
   ========================= */

-- Customer Dimension
INSERT INTO dim_customer (customer_id, name, region)
SELECT DISTINCT customer_id, name, region
FROM stg_customers;

-- Product Dimension
INSERT INTO dim_product (product_id, product_name, price)
SELECT DISTINCT product_id, product_name, price
FROM stg_products;

-- Date Dimension (only completed orders)
INSERT INTO dim_date (full_date)
SELECT DISTINCT order_date
FROM stg_orders
WHERE status = 'COMPLETED';


/* =========================
   LOAD FACT TABLE
   ========================= */

INSERT INTO fact_sales (customer_key, product_key, date_key, quantity, total_amount)
SELECT
    dc.customer_key,
    dp.product_key,
    dd.date_key,
    oi.quantity,
    oi.quantity * dp.price AS total_amount
FROM stg_orders o
JOIN stg_order_items oi
    ON o.order_id = oi.order_id
JOIN dim_customer dc
    ON o.customer_id = dc.customer_id
JOIN dim_product dp
    ON oi.product_id = dp.product_id
JOIN dim_date dd
    ON o.order_date = dd.full_date
WHERE o.status = 'COMPLETED';
