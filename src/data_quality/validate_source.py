
import pandas as pd
from pathlib import Path

# Project source data directory
DATA_DIR = Path("data/source")

# CSV files to inspect
files = [
    "customers.csv",
    "orders.csv",
    "products.csv"
]

for file_name in files:
    file_path = DATA_DIR / file_name

    print("\n" + "=" * 50)
    print(f"FILE: {file_name}")
    print("=" * 50)

    df = pd.read_csv(file_path)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nNumber of rows:", len(df))

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nFirst 5 records:")
    print(df.head())
