
from pathlib import Path
import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BRONZE_DIR = PROJECT_ROOT / "datasets" / "bronze"

# Docker testing kosam output path configurable
SILVER_DIR = Path(
    os.getenv(
        "SILVER_OUTPUT_DIR",
        str(PROJECT_ROOT / "datasets" / "silver")
    )
)


def load_csv(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_csv(records, file_path):
    if not records:
        print(f"No records to save: {file_path.name}")
        return

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    print(f"Saved {len(records)} records: {file_path}")


def clean_text(value):
    return value.strip() if value else ""


def clean_email(value):
    return clean_text(value).lower()


def normalize_label(value):
    return clean_text(value).title()


def parse_date(value):
    value = clean_text(value)
    if not value:
        return ""
    return datetime.strptime(value, "%Y-%m-%d").date().isoformat()


def parse_decimal(value):
    return format(Decimal(clean_text(value)), ".2f")


def parse_integer(value):
    return str(int(clean_text(value)))


def transform_customers(records):
    output = []
    for row in records:
        row = {key: clean_text(value) for key, value in row.items()}
        row["email"] = clean_email(row["email"])
        for field in ("city", "state", "country"):
            row[field] = normalize_label(row[field])
        row["signup_date"] = parse_date(row["signup_date"])
        output.append(row)
    return output


def transform_products(records):
    output = []
    for row in records:
        row = {key: clean_text(value) for key, value in row.items()}
        row["product_name"] = clean_text(row["product_name"])
        row["category"] = normalize_label(row["category"])
        row["brand"] = normalize_label(row["brand"])
        row["unit_price"] = parse_decimal(row["unit_price"])
        row["stock_quantity"] = parse_integer(row["stock_quantity"])
        row["created_date"] = parse_date(row["created_date"])
        output.append(row)
    return output


def transform_orders(records):
    output = []
    for row in records:
        row = {key: clean_text(value) for key, value in row.items()}
        row["order_status"] = normalize_label(row["order_status"])
        row["payment_method"] = normalize_label(row["payment_method"])
        row["shipping_city"] = normalize_label(row["shipping_city"])
        row["shipping_state"] = normalize_label(row["shipping_state"])
        row["order_date"] = parse_date(row["order_date"])
        row["total_amount"] = parse_decimal(row["total_amount"])
        output.append(row)
    return output


def transform_payments(records):
    output = []
    for row in records:
        row = {key: clean_text(value) for key, value in row.items()}
        row["payment_method"] = normalize_label(row["payment_method"])
        row["payment_status"] = normalize_label(row["payment_status"])
        row["payment_date"] = parse_date(row["payment_date"])
        row["paid_amount"] = parse_decimal(row["paid_amount"])
        output.append(row)
    return output


def transform_order_items(records):
    output = []
    for row in records:
        row = {key: clean_text(value) for key, value in row.items()}
        row["quantity"] = parse_integer(row["quantity"])
        row["unit_price"] = parse_decimal(row["unit_price"])
        row["discount_amount"] = parse_decimal(row["discount_amount"])
        row["line_total"] = parse_decimal(row["line_total"])
        output.append(row)
    return output


def run_pipeline():
    transformations = {
        "customers": transform_customers,
        "products": transform_products,
        "orders": transform_orders,
        "payments": transform_payments,
        "order_items": transform_order_items,
    }

    total_records = 0

    print("Starting Silver transformation pipeline...")
    print(f"Bronze input: {BRONZE_DIR}")
    print(f"Silver output: {SILVER_DIR}")

    for dataset, transform in transformations.items():
        source_file = BRONZE_DIR / f"{dataset}.csv"
        target_file = SILVER_DIR / f"{dataset}.csv"

        records = load_csv(source_file)
        transformed_records = transform(records)
        save_csv(transformed_records, target_file)

        print(
            f"{dataset}: {len(records)} input -> "
            f"{len(transformed_records)} output"
        )

        total_records += len(transformed_records)

    print(
        f"\nSilver transformation completed. "
        f"Total records: {total_records}"
    )


if __name__ == "__main__":
    run_pipeline()
