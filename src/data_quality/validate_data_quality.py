
import pandas as pd
from pathlib import Path

# Source directory
DATA_DIR = Path("data/source")

# Load source datasets
customers = pd.read_csv(DATA_DIR / "customers.csv")
orders = pd.read_csv(DATA_DIR / "orders.csv")
products = pd.read_csv(DATA_DIR / "products.csv")

print("\n========== DATA QUALITY REPORT ==========\n")

# 1. Check missing values
print("1. MISSING VALUE CHECK")

for name, df in [
    ("Customers", customers),
    ("Orders", orders),
    ("Products", products)
]:
    missing = df.isnull().sum().sum()
    print(f"{name}: {missing} missing values")

# 2. Check duplicate primary keys
print("\n2. DUPLICATE PRIMARY KEY CHECK")

for name, df, key in [
    ("Customers", customers, "customer_id"),
    ("Orders", orders, "order_id"),
    ("Products", products, "product_id")
]:
    duplicates = df[key].duplicated().sum()
    print(f"{name}: {duplicates} duplicate IDs")

# 3. Check customer references
print("\n3. CUSTOMER REFERENCE CHECK")

invalid_customers = orders[
    ~orders["customer_id"].isin(customers["customer_id"])
]

print("Invalid customer references:", len(invalid_customers))

# 4. Check product references
print("\n4. PRODUCT REFERENCE CHECK")

invalid_products = orders[
    ~orders["product_id"].isin(products["product_id"])
]

print("Invalid product references:", len(invalid_products))

# 5. Check date formats
print("\n5. DATE VALIDATION")

for name, df, column in [
    ("Customers", customers, "registration_date"),
    ("Orders", orders, "order_date")
]:
    dates = pd.to_datetime(
        df[column],
        format="%d-%m-%Y",
        errors="coerce"
    )

    invalid_dates = dates.isna().sum()
    print(f"{name}: {invalid_dates} invalid dates")

# 6. Check order prices against product catalog
print("\n6. PRODUCT PRICE VALIDATION")

price_check = orders.merge(
    products[["product_id", "price"]],
    on="product_id",
    how="left"
)

price_mismatches = (
    price_check["unit_price"] != price_check["price"]
).sum()

print("Price mismatches:", price_mismatches)

# 7. Calculate completed order revenue
print("\n7. BUSINESS METRICS")

orders["total_amount"] = (
    orders["quantity"] * orders["unit_price"]
)

completed_revenue = orders.loc[
    orders["order_status"].str.strip().str.lower() == "completed",
    "total_amount"
].sum()

print(f"Completed revenue: Rs. {completed_revenue:,.2f}")

print("\n========== VALIDATION COMPLETED ==========")
