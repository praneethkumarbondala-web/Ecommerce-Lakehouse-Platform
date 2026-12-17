
from pathlib import Path
import csv
import psycopg2
from psycopg2.extras import execute_values

PROJECT_ROOT = Path(__file__).resolve().parent.parent
GOLD_DIR = PROJECT_ROOT / "datasets" / "gold"

DB_CONFIG = {
    "host": "localhost",
    "port": 5433,
    "database": "retail_dw",
    "user": "retail_user",
    "password": "Retail12345"
}

TABLE_CONFIG = {
    "dim_customer": {
        "table": "ecom_dim_customer",
        "columns": [
            "customer_id", "customer_name", "email",
            "city", "state", "country"
        ]
    },
    "dim_product": {
        "table": "ecom_dim_product",
        "columns": [
            "product_id", "product_name", "category",
            "brand", "unit_price"
        ]
    },
    "dim_date": {
        "table": "ecom_dim_date",
        "columns": [
            "date_key", "full_date", "year",
            "month", "month_name", "quarter", "day"
        ]
    },
    "fact_sales": {
        "table": "ecom_fact_sales",
        "columns": [
            "order_item_id", "order_id", "customer_id",
            "product_id", "date_key", "order_status",
            "payment_method", "quantity", "unit_price",
            "discount_amount", "sales_amount"
        ]
    }
}


def load_csv(file_name):
    file_path = GOLD_DIR / f"{file_name}.csv"

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def insert_records(cursor, file_name, config):
    records = load_csv(file_name)

    if not records:
        print(f"{file_name}: No records found")
        return 0

    columns = config["columns"]
    table = config["table"]

    values = [
        tuple(row[column] for column in columns)
        for row in records
    ]

    column_names = ", ".join(columns)
    query = f"""
        INSERT INTO {table} ({column_names})
        VALUES %s
        ON CONFLICT DO NOTHING
    """

    execute_values(cursor, query, values)

    print(f"{table}: {len(records)} source rows processed")
    return len(records)


def main():
    connection = None

    try:
        connection = psycopg2.connect(**DB_CONFIG)
        cursor = connection.cursor()

        print("Connected to PostgreSQL")

        total = 0

        for file_name, config in TABLE_CONFIG.items():
            total += insert_records(cursor, file_name, config)

        connection.commit()
        print(f"\nGold data loading completed. Source rows: {total}")

    except Exception as error:
        if connection:
            connection.rollback()
        print("Data loading failed:", error)

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    main()
