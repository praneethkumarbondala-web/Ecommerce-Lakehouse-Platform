from pathlib import Path
import csv
from datetime import datetime


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent

SOURCE_DIR = PROJECT_ROOT / "datasets" / "source"
BRONZE_DIR = PROJECT_ROOT / "datasets" / "bronze"
QUARANTINE_DIR = PROJECT_ROOT / "datasets" / "quarantine"


def load_csv(file_path):
    """Read a CSV file and return its records."""

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

def validate_customers(customers):
    valid_records = []
    rejected_records = []
    seen_customer_ids = set()

    required_fields = [
        "customer_id",
        "first_name",
        "last_name",
        "email",
        "country",
    ]

    for row in customers:
        errors = []

        # Mandatory field validation
        for field in required_fields:
            if not row.get(field, "").strip():
                errors.append(f"Missing {field}")

        # Duplicate customer ID validation
        customer_id = row.get("customer_id", "").strip()

        if customer_id:
            if customer_id in seen_customer_ids:
                errors.append("Duplicate customer_id")
            else:
                seen_customer_ids.add(customer_id)

        if errors:
            row["rejection_reason"] = "; ".join(errors)
            rejected_records.append(row)
        else:
            valid_records.append(row)

    return valid_records, rejected_records



def validate_products(products):
    valid_records = []
    rejected_records = []
    seen_product_ids = set()

    required_fields = [
        "product_id",
        "product_name",
        "category",
    ]

    for row in products:
        errors = []

        # Mandatory field validation
        for field in required_fields:
            if not row.get(field, "").strip():
                errors.append(f"Missing {field}")

        # Duplicate product ID validation
        product_id = row.get("product_id", "").strip()

        if product_id:
            if product_id in seen_product_ids:
                errors.append("Duplicate product_id")
            else:
                seen_product_ids.add(product_id)

        # Unit price validation
        try:
            unit_price = float(row.get("unit_price", ""))

            if unit_price < 0:
                errors.append("Negative unit_price")

        except (ValueError, TypeError):
            errors.append("Invalid unit_price")

        if errors:
            row["rejection_reason"] = "; ".join(errors)
            rejected_records.append(row)
        else:
            valid_records.append(row)

    return valid_records, rejected_records


def validate_orders(orders, valid_customer_ids):
    valid_records = []
    rejected_records = []
    seen_order_ids = set()

    allowed_statuses = {
        "Delivered",
        "Shipped",
        "Pending",
        "Cancelled"
    }

    required_fields = [
        "order_id",
        "customer_id",
        "order_date",
        "order_status",
        "total_amount"
    ]

    for row in orders:
        errors = []

        # Check mandatory fields
        for field in required_fields:
            if not row.get(field, "").strip():
                errors.append(f"Missing {field}")

        # Check duplicate order_id
        order_id = row.get("order_id", "").strip()

        if order_id:
            if order_id in seen_order_ids:
                errors.append("Duplicate order_id")
            else:
                seen_order_ids.add(order_id)

        # Check customer_id reference
        customer_id = row.get("customer_id", "").strip()

        if customer_id and customer_id not in valid_customer_ids:
            errors.append("Unknown customer_id")

        # Check order_date format
        order_date = row.get("order_date", "").strip()

        if order_date:
            try:
                datetime.strptime(order_date, "%Y-%m-%d")
            except ValueError:
                errors.append("Invalid order_date format")

        # Check order_status
        order_status = row.get("order_status", "").strip()

        if order_status and order_status not in allowed_statuses:
            errors.append("Invalid order_status")

        # Check total_amount
        try:
            total_amount = float(row.get("total_amount", ""))

            if total_amount < 0:
                errors.append("Negative total_amount")

        except (ValueError, TypeError):
            errors.append("Invalid total_amount")

        # Separate valid and rejected records
        if errors:
            row["rejection_reason"] = "; ".join(errors)
            rejected_records.append(row)
        else:
            valid_records.append(row)

    return valid_records, rejected_records



def validate_payments(payments, valid_order_ids):
    valid_records = []
    rejected_records = []
    seen_payment_ids = set()

    allowed_statuses = {
        "Success",
        "Pending",
        "Failed"
    }

    required_fields = [
        "payment_id",
        "order_id",
        "payment_method",
        "payment_status",
        "paid_amount"
    ]

    for row in payments:
        errors = []

        # 1. Mandatory field validation
        for field in required_fields:
            if not row.get(field, "").strip():
                errors.append(f"Missing {field}")

        # 2. Duplicate payment_id validation
        payment_id = row.get("payment_id", "").strip()

        if payment_id:
            if payment_id in seen_payment_ids:
                errors.append("Duplicate payment_id")
            else:
                seen_payment_ids.add(payment_id)

        # 3. Foreign key validation
        order_id = row.get("order_id", "").strip()

        if order_id and order_id not in valid_order_ids:
            errors.append("Unknown order_id")

        # 4. Payment status validation
        payment_status = row.get("payment_status", "").strip()

        if payment_status and payment_status not in allowed_statuses:
            errors.append("Invalid payment_status")

        # 5. Paid amount validation
        try:
            paid_amount = float(row.get("paid_amount", ""))

            if paid_amount < 0:
                errors.append("Negative paid_amount")

        except (ValueError, TypeError):
            errors.append("Invalid paid_amount")

        # 6. Separate valid and rejected records
        if errors:
            row["rejection_reason"] = "; ".join(errors)
            rejected_records.append(row)
        else:
            valid_records.append(row)

    return valid_records, rejected_records


def validate_order_items(order_items, valid_order_ids, valid_product_ids):
    valid_records = []
    rejected_records = []
    seen_order_item_ids = set()

    required_fields = [
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "unit_price",
        "discount_amount",
        "line_total"
    ]

    for row in order_items:
        errors = []

        # 1. Mandatory field validation
        for field in required_fields:
            if not row.get(field, "").strip():
                errors.append(f"Missing {field}")

        # 2. Duplicate order_item_id validation
        order_item_id = row.get("order_item_id", "").strip()

        if order_item_id:
            if order_item_id in seen_order_item_ids:
                errors.append("Duplicate order_item_id")
            else:
                seen_order_item_ids.add(order_item_id)

        # 3. Order foreign key validation
        order_id = row.get("order_id", "").strip()

        if order_id and order_id not in valid_order_ids:
            errors.append("Unknown order_id")

        # 4. Product foreign key validation
        product_id = row.get("product_id", "").strip()

        if product_id and product_id not in valid_product_ids:
            errors.append("Unknown product_id")

        # 5. Quantity validation
        try:
            quantity = int(row.get("quantity", ""))

            if quantity <= 0:
                errors.append("Invalid quantity")

        except (ValueError, TypeError):
            quantity = 0
            errors.append("Quantity must be an integer")

        # 6. Unit price validation
        try:
            unit_price = float(row.get("unit_price", ""))

            if unit_price < 0:
                errors.append("Negative unit_price")

        except (ValueError, TypeError):
            unit_price = 0
            errors.append("Invalid unit_price")

        # 7. Discount validation
        try:
            discount_amount = float(row.get("discount_amount", ""))

            if discount_amount < 0:
                errors.append("Negative discount_amount")

            if discount_amount > (quantity * unit_price):
                errors.append("Discount exceeds item total")

        except (ValueError, TypeError):
            discount_amount = 0
            errors.append("Invalid discount_amount")

        # 8. Line total validation
        try:
            line_total = float(row.get("line_total", ""))

            if line_total < 0:
                errors.append("Negative line_total")

        except (ValueError, TypeError):
            errors.append("Invalid line_total")

        # 9. Separate valid and rejected records
        if errors:
            row["rejection_reason"] = "; ".join(errors)
            rejected_records.append(row)
        else:
            valid_records.append(row)

    return valid_records, rejected_records




def save_quarantine(records, file_path):
    if not records:
        print("No rejected records to save.")
        return

    fieldnames = list(records[0].keys())

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print("Quarantine file saved:", file_path)
    print("Rejected records saved:", len(records))

def save_bronze(records, file_path):
    if not records:
        print("No valid records to save.")
        return

    file_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        key for key in records[0].keys()
        if key != "rejection_reason"
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print("Bronze file saved:", file_path)
    print("Valid records saved:", len(records))




if __name__ == "__main__":
    print("Starting data quality pipeline...")

    # STEP 1: Load and validate customers
    customers = load_csv(SOURCE_DIR / "customers.csv")

    valid_customers, rejected_customers = validate_customers(customers)

    print("\nCustomer validation:")
    print("Total:", len(customers))
    print("Valid:", len(valid_customers))
    print("Rejected:", len(rejected_customers))

    save_quarantine(
        rejected_customers,
        QUARANTINE_DIR / "invalid_customers.csv"
    )

    save_bronze(
        valid_customers,
        BRONZE_DIR / "customers.csv"
    )

    # STEP 2: Load and validate products
    products = load_csv(SOURCE_DIR / "products.csv")

    valid_products, rejected_products = validate_products(products)

    print("\nProduct validation:")
    print("Total:", len(products))
    print("Valid:", len(valid_products))
    print("Rejected:", len(rejected_products))

    save_quarantine(
        rejected_products,
        QUARANTINE_DIR / "invalid_products.csv"
    )

    save_bronze(
        valid_products,
        BRONZE_DIR / "products.csv"
    )

    # STEP 3: Prepare valid customer IDs for referential validation
    valid_customer_ids = {
        row["customer_id"] for row in valid_customers
    }

    # STEP 4: Load and validate orders
    orders = load_csv(SOURCE_DIR / "orders.csv")

    valid_orders, rejected_orders = validate_orders(
        orders,
        valid_customer_ids
    )

    print("\nOrder validation:")
    print("Total:", len(orders))
    print("Valid:", len(valid_orders))
    print("Rejected:", len(rejected_orders))

    # STEP 5: Save rejected orders to Quarantine
    save_quarantine(
        rejected_orders,
        QUARANTINE_DIR / "invalid_orders.csv"
    )

    # STEP 6: Save valid orders to Bronze
    save_bronze(
        valid_orders,
        BRONZE_DIR / "orders.csv"
    )

    
    # STEP 7: Prepare valid order IDs
    valid_order_ids = {
        row["order_id"] for row in valid_orders
    }

    # STEP 8: Load and validate payments
    payments = load_csv(SOURCE_DIR / "payments.csv")

    valid_payments, rejected_payments = validate_payments(
        payments,
        valid_order_ids
    )

    print("\nPayment validation:")
    print("Total:", len(payments))
    print("Valid:", len(valid_payments))
    print("Rejected:", len(rejected_payments))

    # STEP 9: Save rejected payments
    save_quarantine(
        rejected_payments,
        QUARANTINE_DIR / "invalid_payments.csv"
    )

    # STEP 10: Save valid payments
    save_bronze(
        valid_payments,
        BRONZE_DIR / "payments.csv"
    )


    # STEP 11: Prepare valid product IDs
    valid_product_ids = {
        row["product_id"] for row in valid_products
    }

    # STEP 12: Load and validate order items
    order_items = load_csv(SOURCE_DIR / "order_items.csv")

    valid_order_items, rejected_order_items = validate_order_items(
        order_items,
        valid_order_ids,
        valid_product_ids
    )

    print("\nOrder Items validation:")
    print("Total:", len(order_items))
    print("Valid:", len(valid_order_items))
    print("Rejected:", len(rejected_order_items))

    # STEP 13: Save rejected order items
    save_quarantine(
        rejected_order_items,
        QUARANTINE_DIR / "invalid_order_items.csv"
    )

    # STEP 14: Save valid order items
    save_bronze(
        valid_order_items,
        BRONZE_DIR / "order_items.csv"
    )

    print("\nData quality pipeline completed.")
