
import csv
from pathlib import Path

base_path = Path("datasets")

mapping = {
    "customers.csv": "dim_customer.csv",
    "products.csv": "dim_product.csv",
    "order_items.csv": "fact_sales.csv"
}

def count_records(file_path):
    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        return sum(1 for _ in csv.DictReader(file))

print("SILVER vs GOLD RECONCILIATION")
print("-" * 55)

for silver_file, gold_file in mapping.items():
    silver_path = base_path / "silver" / silver_file
    gold_path = base_path / "gold" / gold_file

    silver_count = count_records(silver_path)
    gold_count = count_records(gold_path)

    status = "PASS" if silver_count == gold_count else "CHECK"

    print(
        f"{silver_file}: Silver={silver_count}, "
        f"Gold={gold_count} | {status}"
    )
