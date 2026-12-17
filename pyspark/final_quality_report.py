import csv
import subprocess
from pathlib import Path

BASE = Path("datasets")

def csv_count(path):
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        return sum(1 for _ in csv.DictReader(file))

def db_query(query):
    result = subprocess.run(
        [
            "docker", "exec", "retail-postgres",
            "psql", "-U", "retail_user", "-d", "retail_dw",
            "-t", "-A", "-c", query
        ],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())
    return result.stdout.strip()

checks = []

def add_check(name, passed, details):
    checks.append((name, passed, details))
    print(f"{'PASS' if passed else 'CHECK'} | {name} | {details}")

print("=" * 65)
print("E-COMMERCE LAKEHOUSE - FINAL DATA QUALITY REPORT")
print("=" * 65)

# 1. Silver vs Gold row-count reconciliation
print("\n1. SILVER vs GOLD RECONCILIATION")

mapping = {
    "customers.csv": "dim_customer.csv",
    "products.csv": "dim_product.csv",
    "order_items.csv": "fact_sales.csv"
}

for silver_file, gold_file in mapping.items():
    silver_count = csv_count(BASE / "silver" / silver_file)
    gold_count = csv_count(BASE / "gold" / gold_file)

    add_check(
        f"{silver_file} reconciliation",
        silver_count == gold_count,
        f"Silver={silver_count}, Gold={gold_count}"
    )

# 2. Orders and Payments required-field validation
print("\n2. ORDERS & PAYMENTS VALIDATION")

required_fields = {
    "orders.csv": ["order_id", "customer_id", "order_date", "order_status"],
    "payments.csv": ["payment_id", "order_id", "payment_method", "paid_amount"]
}

for filename, fields in required_fields.items():
    path = BASE / "silver" / filename

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        headers = reader.fieldnames or []

    missing_columns = [field for field in fields if field not in headers]
    null_count = sum(
        1 for row in rows
        for field in fields
        if field in headers and not (row.get(field) or "").strip()
    )

    passed = not missing_columns and null_count == 0

    add_check(
        filename,
        passed,
        f"Rows={len(rows)}, Missing columns={missing_columns}, Null fields={null_count}"
    )

# 3. PostgreSQL fact-table quality
print("\n3. POSTGRESQL FACT TABLE VALIDATION")

fact_query = """
SELECT
    COUNT(*),
    COUNT(DISTINCT order_item_id),
    COUNT(*) FILTER (WHERE customer_id IS NULL),
    COUNT(*) FILTER (WHERE product_id IS NULL),
    COUNT(*) FILTER (WHERE quantity IS NULL OR quantity <= 0),
    COUNT(*) FILTER (WHERE sales_amount IS NULL OR sales_amount < 0)
FROM ecom_fact_sales;
"""

fact_values = [int(value) for value in db_query(fact_query).split("|")]

total, unique_items, null_customers, null_products, invalid_qty, invalid_sales = fact_values

add_check(
    "Fact table duplicates",
    total == unique_items,
    f"Rows={total}, Unique order items={unique_items}"
)

add_check("Null customer IDs", null_customers == 0, f"Count={null_customers}")
add_check("Null product IDs", null_products == 0, f"Count={null_products}")
add_check("Invalid quantities", invalid_qty == 0, f"Count={invalid_qty}")
add_check("Invalid sales amounts", invalid_sales == 0, f"Count={invalid_sales}")

# 4. Foreign-key integrity
print("\n4. FOREIGN KEY VALIDATION")

fk_query = """
SELECT
    COUNT(*) FILTER (WHERE c.customer_id IS NULL),
    COUNT(*) FILTER (WHERE p.product_id IS NULL),
    COUNT(*) FILTER (WHERE d.date_key IS NULL)
FROM ecom_fact_sales f
LEFT JOIN ecom_dim_customer c ON f.customer_id = c.customer_id
LEFT JOIN ecom_dim_product p ON f.product_id = p.product_id
LEFT JOIN ecom_dim_date d ON f.date_key = d.date_key;
"""

fk_values = [int(value) for value in db_query(fk_query).split("|")]
fk_names = ["Unmatched customers", "Unmatched products", "Unmatched dates"]

for name, count in zip(fk_names, fk_values):
    add_check(name, count == 0, f"Count={count}")

# Final summary
passed_count = sum(1 for _, passed, _ in checks if passed)
failed_count = len(checks) - passed_count

print("\n" + "=" * 65)
print("FINAL SUMMARY")
print("=" * 65)
print(f"Total checks : {len(checks)}")
print(f"Passed       : {passed_count}")
print(f"Needs review : {failed_count}")

if failed_count == 0:
    print("OVERALL STATUS: ALL CHECKS PASSED")
else:
    print("OVERALL STATUS: SOME CHECKS NEED REVIEW")