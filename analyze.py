from pathlib import Path
import sqlite3
import pandas as pd

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / "orders.csv", parse_dates=["date"])
df["product"] = df["product"].str.strip()
df = df.drop_duplicates()
assert df.order_id.is_unique and not df.isna().any().any()
assert df.status.isin(["Kept", "Returned"]).all()

# All returns are fully refunded. A returned order contributes zero net sales.
df["gross"] = df.qty * df.price
df["net"] = df.gross.where(df.status == "Kept", 0)
df["month"] = df.date.dt.strftime("%Y-%m")
monthly = df.groupby("month")[["gross", "net"]].sum()

# Query the clean data using SQLite, which comes with Python.
with sqlite3.connect(":memory:") as db:
    df.to_sql("orders", db, index=False)
    products = pd.read_sql_query((folder / "products.sql").read_text(), db)

assert products.net.sum() == monthly.net.sum()
assert (products.gross - products.refunds == products.net).all()
print(products.to_string(index=False))
print(monthly)
print("Orders:", len(df), "Returned:", (df.status == "Returned").sum())
print("Net sales (INR):", df.net.sum())
products.to_csv(folder / "product_summary.csv", index=False)
monthly.to_csv(folder / "monthly_sales.csv")

from charts import dashboard
dashboard(products, monthly, folder)
