import csv
from pathlib import Path

base_path = Path("datasets/silver")

files = {
    "orders.csv": ["order_id", "customer_id", "order_date", "order_status"],
    "payments.csv": ["payment_id", "order_id", "payment_method", "paid_amount"]
}

print("ORDERS & PAYMENTS SOURCE VALIDATION")
print("-" * 55)

for filename, required_columns in files.items():
    file_path = base_path / filename

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    missing_columns = [
        column for column in required_columns
        if column not in (reader.fieldnames or [])
    ]

    null_counts = {
        column: sum(
            1 for row in rows
            if not row.get(column) or not row[column].strip()
        )
        for column in required_columns
        if column not in missing_columns
    }

    print(f"\n{filename}")
    print(f"Total records: {len(rows)}")
    print(f"Missing columns: {missing_columns or 'None'}")
    print(f"Null values: {null_counts}")

    if not missing_columns and all(count == 0 for count in null_counts.values()):
        print("Status: PASS")
    else:
        print("Status: CHECK")