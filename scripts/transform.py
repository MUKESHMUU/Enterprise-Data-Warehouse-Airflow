import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="enterprise_dw"
)

cursor = conn.cursor()

print("Starting transformation...")

# Clear warehouse tables (idempotent load)
cursor.execute("DELETE FROM fact_sales")
cursor.execute("DELETE FROM dim_customer")
cursor.execute("DELETE FROM dim_product")
cursor.execute("DELETE FROM dim_date")

# Load dimensions
cursor.execute("""
    INSERT INTO dim_customer (customer_id, name, region)
    SELECT DISTINCT customer_id, name, region
    FROM stg_customers
""")

cursor.execute("""
    INSERT INTO dim_product (product_id, product_name, price)
    SELECT DISTINCT product_id, product_name, price
    FROM stg_products
""")

cursor.execute("""
    INSERT INTO dim_date (full_date)
    SELECT DISTINCT order_date
    FROM stg_orders
    WHERE status = 'COMPLETED'
""")

# Load fact table
cursor.execute("""
    INSERT INTO fact_sales (customer_key, product_key, date_key, quantity, total_amount)
    SELECT
        dc.customer_key,
        dp.product_key,
        dd.date_key,
        oi.quantity,
        oi.quantity * dp.price
    FROM stg_orders o
    JOIN stg_order_items oi ON o.order_id = oi.order_id
    JOIN dim_customer dc ON o.customer_id = dc.customer_id
    JOIN dim_product dp ON oi.product_id = dp.product_id
    JOIN dim_date dd ON o.order_date = dd.full_date
    WHERE o.status = 'COMPLETED'
""")

conn.commit()
cursor.close()
conn.close()

print("Transformation completed successfully")
