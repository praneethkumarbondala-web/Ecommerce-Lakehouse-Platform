
from pathlib import Path
import csv
from datetime import datetime
from decimal import Decimal

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SILVER_DIR = PROJECT_ROOT / "datasets" / "silver"
GOLD_DIR = PROJECT_ROOT / "datasets" / "gold"


def load_csv(name):
    with open(SILVER_DIR / f"{name}.csv", "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def save_csv(name, records):
    if not records:
        print(f"No records to save: {name}")
        return

    GOLD_DIR.mkdir(parents=True, exist_ok=True)

    with open(GOLD_DIR / f"{name}.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    print(f"{name}: {len(records)} records saved")


def build_dimensions(customers, products, orders):
    dim_customers = []
    for row in customers:
        dim_customers.append({
            "customer_id": row["customer_id"],
            "customer_name": f'{row["first_name"]} {row["last_name"]}',
            "email": row["email"],
            "city": row["city"],
            "state": row["state"],
            "country": row["country"],
        })

    dim_products = []
    for row in products:
        dim_products.append({
            "product_id": row["product_id"],
            "product_name": row["product_name"],
            "category": row["category"],
            "brand": row["brand"],
            "unit_price": row["unit_price"],
        })

    date_values = sorted({row["order_date"] for row in orders})
    dim_dates = []

    for date_value in date_values:
        date = datetime.strptime(date_value, "%Y-%m-%d")
        dim_dates.append({
            "date_key": date.strftime("%Y%m%d"),
            "full_date": date_value,
            "year": date.year,
            "month": date.month,
            "month_name": date.strftime("%B"),
            "quarter": f"Q{((date.month - 1) // 3) + 1}",
            "day": date.day,
        })

    return dim_customers, dim_products, dim_dates


def build_fact_sales(order_items, orders, customers, products):
    order_lookup = {row["order_id"]: row for row in orders}
    customer_lookup = {row["customer_id"]: row for row in customers}
    product_lookup = {row["product_id"]: row for row in products}

    facts = []

    for item in order_items:
        order = order_lookup.get(item["order_id"])
        if not order:
            continue

        customer = customer_lookup.get(order["customer_id"])
        product = product_lookup.get(item["product_id"])

        if not customer or not product:
            continue

        order_date = datetime.strptime(order["order_date"], "%Y-%m-%d")
        quantity = int(item["quantity"])
        unit_price = Decimal(item["unit_price"])
        discount = Decimal(item["discount_amount"])
        line_total = Decimal(item["line_total"])

        facts.append({
            "order_item_id": item["order_item_id"],
            "order_id": order["order_id"],
            "customer_id": customer["customer_id"],
            "product_id": product["product_id"],
            "date_key": order_date.strftime("%Y%m%d"),
            "order_status": order["order_status"],
            "payment_method": order["payment_method"],
            "quantity": quantity,
            "unit_price": f"{unit_price:.2f}",
            "discount_amount": f"{discount:.2f}",
            "sales_amount": f"{line_total:.2f}",
        })

    return facts


def run_gold_pipeline():
    print("Starting Gold Layer pipeline...")

    customers = load_csv("customers")
    products = load_csv("products")
    orders = load_csv("orders")
    order_items = load_csv("order_items")

    dim_customers, dim_products, dim_dates = build_dimensions(
        customers, products, orders
    )

    fact_sales = build_fact_sales(
        order_items, orders, customers, products
    )

    save_csv("dim_customer", dim_customers)
    save_csv("dim_product", dim_products)
    save_csv("dim_date", dim_dates)
    save_csv("fact_sales", fact_sales)

    print("\nGold Layer completed!")
    print(f"Fact sales rows: {len(fact_sales)}")


if __name__ == "__main__":
    run_gold_pipeline()
