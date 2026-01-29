import pandas as pd
import mysql.connector

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="enterprise_dw"
)
cursor = conn.cursor()

CSV_PATH = "/home/mukeshmuu/enterprise_dw/data/online_retail.csv"

print("Reading real retail dataset...")
df = pd.read_csv(CSV_PATH)

# Basic cleaning (real-world)
df = df.dropna(subset=["CustomerID"])
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

# Rename columns to match DB
df.columns = [
    "invoice_no",
    "stock_code",
    "description",
    "quantity",
    "invoice_date",
    "unit_price",
    "customer_id",
    "country"
]

print("Loading data into stg_online_retail...")

cursor.execute("DELETE FROM stg_online_retail")

insert_sql = """
INSERT INTO stg_online_retail
(invoice_no, stock_code, description, quantity, invoice_date, unit_price, customer_id, country)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

for _, row in df.iterrows():
    cursor.execute(insert_sql, tuple(row))

conn.commit()
cursor.close()
conn.close()

print("Staging load completed successfully")
