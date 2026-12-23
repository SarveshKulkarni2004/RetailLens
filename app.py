from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title="RetailLens", layout="wide")
folder = Path(__file__).parent
df = pd.read_csv(folder / "orders.csv", parse_dates=["date"])
df["product"] = df["product"].str.strip()
df = df.drop_duplicates()
df["month"] = df.date.dt.strftime("%Y-%m")

st.title("RetailLens")
st.caption("Retail sales and returns  /  Simulated orders  /  INR")
a, b = st.columns(2)
product = a.selectbox("Product", ["All products"] + sorted(df["product"].unique()))
month = b.selectbox("Order month", ["All months"] + sorted(df.month.unique()))
if product != "All products":
    df = df[df["product"] == product]
if month != "All months":
    df = df[df.month == month]
if df.empty:
    st.info("No orders match these filters.")
    st.stop()

with sqlite3.connect(":memory:") as db:
    df.to_sql("orders", db, index=False)
    summary = pd.read_sql_query((folder / "products.sql").read_text(), db)

returned = df.status == "Returned"
df["net"] = (df.qty * df.price).where(~returned, 0)
a, b, c, d = st.columns(4)
a.metric("Orders", f"{len(df):,}")
b.metric("Net sales", f"₹{df.net.sum():,}")
c.metric("Refunds", f"₹{summary.refunds.sum():,}")
d.metric("Return rate", f"{returned.mean():.1%}")
left, right = st.columns(2)
with left:
    st.subheader("Net sales by product (₹)")
    st.bar_chart(summary, x="product", y="net", color="#08776e")
with right:
    st.subheader("Orders returned (%)")
    st.bar_chart(summary, x="product", y="return_pct", color="#c34521")
if month == "All months":
    st.subheader("Monthly net sales (₹)")
    st.line_chart(df.groupby("month").net.sum(), color="#08776e")
else:
    st.subheader("Daily net sales (₹)")
    st.line_chart(df.groupby("date").net.sum().resample("D").sum(), color="#08776e")
st.subheader("Product breakdown")
st.dataframe(summary, hide_index=True)
st.caption("Net sales equal gross sales less full refunds. Returns are counted in the original order month.")
st.download_button("Download filtered summary", summary.to_csv(index=False), "summary.csv", "text/csv")
