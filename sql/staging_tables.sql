CREATE TABLE stg_customers (
    customer_id INT,
    name VARCHAR(100),
    region VARCHAR(50)
);

CREATE TABLE stg_products (
    product_id INT,
    product_name VARCHAR(100),
    price DECIMAL(10,2)
);

CREATE TABLE stg_orders (
    order_id INT,
    customer_id INT,
    order_date DATE,
    status VARCHAR(20)
);

CREATE TABLE stg_order_items (
    order_item_id INT,
    order_id INT,
    product_id INT,
    quantity INT
);
