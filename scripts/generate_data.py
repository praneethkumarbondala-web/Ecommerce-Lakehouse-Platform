
from pathlib import Path

import csv
import random
from datetime import date, timedelta


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = PROJECT_ROOT / "datasets" / "source"


def generate_customers():
    file_path = SOURCE_DIR / "customers.csv"

    print("\nPreparing customer dataset:", file_path.name)

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        existing_customers = list(reader)

    print("Existing customers:", len(existing_customers))

    target_count = 250

    cities = [
        ("Hyderabad", "Telangana"),
        ("Vijayawada", "Andhra Pradesh"),
        ("Bengaluru", "Karnataka"),
        ("Chennai", "Tamil Nadu"),
        ("Mumbai", "Maharashtra"),
        ("Pune", "Maharashtra"),
        ("Delhi", "Delhi"),
        ("Kolkata", "West Bengal"),
        ("Jaipur", "Rajasthan"),
        ("Coimbatore", "Tamil Nadu"),
    ]

    first_names = [
        "Ravi", "Priya", "Arjun", "Neha", "Kiran",
        "Sneha", "Manoj", "Ananya", "Vikram", "Divya",
        "Rahul", "Pooja", "Suresh", "Meena", "Ajay",
    ]

    last_names = [
        "Kumar", "Sharma", "Reddy", "Patel", "Verma",
        "Rao", "Das", "Iyer", "Singh", "Naidu",
    ]

    for number in range(len(existing_customers) + 1, target_count + 1):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        city, state = random.choice(cities)

        customer = {
            "customer_id": f"CUST{number:03d}",
            "first_name": first_name,
            "last_name": last_name,
            "email": f"customer{number:03d}@example.com",
            "phone": f"9{number:09d}",
            "city": city,
            "state": state,
            "country": "India",
            "signup_date": date(2025, 1, 1) + timedelta(
                days=random.randint(0, 364)
            ),
        }

        existing_customers.append(customer)

    fieldnames = [
        "customer_id",
        "first_name",
        "last_name",
        "email",
        "phone",
        "city",
        "state",
        "country",
        "signup_date",
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_customers)

    print("Customers after generation:", len(existing_customers))
    print("Customer dataset saved successfully!")


def generate_products():
    file_path = SOURCE_DIR / "products.csv"

    print("\nPreparing product dataset:", file_path.name)

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        existing_products = list(reader)

    print("Existing products:", len(existing_products))

    target_count = 200

    product_types = [
        ("Wireless Mouse", "Electronics", "Logitech"),
        ("Keyboard", "Electronics", "Redragon"),
        ("USB Cable", "Accessories", "Anker"),
        ("Office Chair", "Furniture", "GreenSoul"),
        ("Notebook", "Stationery", "Classmate"),
        ("Headphones", "Electronics", "Sony"),
        ("Water Bottle", "Home", "Milton"),
        ("Laptop Stand", "Accessories", "Portronics"),
        ("Backpack", "Bags", "Skybags"),
        ("Desk Lamp", "Home", "Philips"),
    ]

    for number in range(len(existing_products) + 1, target_count + 1):
        product_name, category, brand = random.choice(product_types)

        product = {
            "product_id": f"PROD{number:03d}",
            "product_name": f"{product_name} {number}",
            "category": category,
            "brand": brand,
            "unit_price": round(random.uniform(100, 10000), 2),
            "stock_quantity": random.randint(10, 500),
            "supplier_id": f"SUP{random.randint(1, 10):03d}",
            "created_date": date(2025, 1, 1) + timedelta(
                days=random.randint(0, 364)
            ),
        }

        existing_products.append(product)

    fieldnames = [
        "product_id",
        "product_name",
        "category",
        "brand",
        "unit_price",
        "stock_quantity",
        "supplier_id",
        "created_date",
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_products)

    print("Products after generation:", len(existing_products))
    print("Product dataset saved successfully!")



def generate_orders():
    file_path = SOURCE_DIR / "orders.csv"

    print("\nPreparing orders dataset:", file_path.name)

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        existing_orders = list(reader)

    print("Existing orders:", len(existing_orders))

    target_count = 500

    order_statuses = [
        "Delivered", "Shipped", "Pending", "Cancelled"
    ]

    payment_methods = [
        "UPI", "Credit Card", "Debit Card",
        "COD", "Net Banking"
    ]

    cities = [
        ("Hyderabad", "Telangana"),
        ("Vijayawada", "Andhra Pradesh"),
        ("Bengaluru", "Karnataka"),
        ("Chennai", "Tamil Nadu"),
        ("Mumbai", "Maharashtra"),
        ("Pune", "Maharashtra"),
        ("Delhi", "Delhi"),
        ("Kolkata", "West Bengal"),
        ("Jaipur", "Rajasthan"),
        ("Coimbatore", "Tamil Nadu"),
    ]

    for number in range(len(existing_orders) + 1, target_count + 1):
        city, state = random.choice(cities)

        order = {
            "order_id": f"ORD{number:03d}",
            "customer_id": f"CUST{random.randint(1, 250):03d}",
            "order_date": date(2025, 1, 1) + timedelta(
                days=random.randint(0, 364)
            ),
            "order_status": random.choice(order_statuses),
            "payment_method": random.choice(payment_methods),
            "shipping_city": city,
            "shipping_state": state,
            "total_amount": round(random.uniform(100, 15000), 2),
        }

        existing_orders.append(order)

    fieldnames = [
        "order_id",
        "customer_id",
        "order_date",
        "order_status",
        "payment_method",
        "shipping_city",
        "shipping_state",
        "total_amount",
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_orders)

    print("Orders after generation:", len(existing_orders))
    print("Orders dataset saved successfully!")


def generate_payments():
    file_path = SOURCE_DIR / "payments.csv"

    print("\nPreparing payments dataset:", file_path.name)

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        existing_payments = list(reader)

    print("Existing payments:", len(existing_payments))

    target_count = 350

    payment_statuses = ["Success", "Pending", "Failed"]
    payment_methods = [
        "UPI", "Credit Card", "Debit Card",
        "COD", "Net Banking"
    ]

    existing_order_ids = {
        payment["order_id"] for payment in existing_payments
    }

    for number in range(len(existing_payments) + 1, target_count + 1):
        available_orders = [
            f"ORD{order_number:03d}"
            for order_number in range(1, 501)
            if f"ORD{order_number:03d}" not in existing_order_ids
        ]

        if not available_orders:
            break

        order_id = random.choice(available_orders)
        existing_order_ids.add(order_id)

        status = random.choice(payment_statuses)
        amount = round(random.uniform(100, 15000), 2)

        if status == "Failed":
            amount = 0.00

        payment = {
            "payment_id": f"PAY{number:03d}",
            "order_id": order_id,
            "payment_date": date(2025, 1, 1) + timedelta(
                days=random.randint(0, 364)
            ),
            "payment_method": random.choice(payment_methods),
            "payment_status": status,
            "transaction_id": f"TXN{10000 + number}",
            "paid_amount": amount,
            "currency": "INR",
        }

        existing_payments.append(payment)

    fieldnames = [
        "payment_id",
        "order_id",
        "payment_date",
        "payment_method",
        "payment_status",
        "transaction_id",
        "paid_amount",
        "currency",
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_payments)

    print("Payments after generation:", len(existing_payments))
    print("Payments dataset saved successfully!")


def generate_order_items():
    file_path = SOURCE_DIR / "order_items.csv"

    print("\nPreparing order items dataset:", file_path.name)

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        existing_items = list(reader)

    print("Existing order items:", len(existing_items))

    target_count = 200

    existing_item_ids = {
        item["order_item_id"] for item in existing_items
    }

    for number in range(len(existing_items) + 1, target_count + 1):
        order_id = f"ORD{random.randint(1, 500):03d}"
        product_id = f"PROD{random.randint(1, 200):03d}"

        quantity = random.randint(1, 5)
        unit_price = round(random.uniform(100, 10000), 2)
        discount_amount = round(
            unit_price * quantity * random.uniform(0, 0.15), 2
        )
        line_total = round(
            (quantity * unit_price) - discount_amount, 2
        )

        item_id = f"ITEM{number:03d}"

        if item_id in existing_item_ids:
            continue

        item = {
            "order_item_id": item_id,
            "order_id": order_id,
            "product_id": product_id,
            "quantity": quantity,
            "unit_price": unit_price,
            "discount_amount": discount_amount,
            "line_total": line_total,
        }

        existing_items.append(item)

    fieldnames = [
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "unit_price",
        "discount_amount",
        "line_total",
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_items)

    print("Order items after generation:", len(existing_items))
    print("Order items dataset saved successfully!")





if __name__ == "__main__":
    generate_customers()
    generate_products()
    generate_orders()
    generate_payments()
    generate_order_items()
