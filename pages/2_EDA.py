
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page settings
st.set_page_config(page_title="EDA Analysis", page_icon="📊", layout="wide")

st.title("📊 Exploratory Data Analysis")
st.write("Explore purchasing patterns and transaction trends.")

# Loading cleaned dataset
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "outputs" / "cleaned_transactions.csv"

df = pd.read_csv(DATA_PATH, low_memory=False)

# Converting date column
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# Summary metrics
basket_size = df.groupby("transaction_id")[
    "product_description"
].nunique()

average_items = basket_size.mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", f"{len(df):,}")
col2.metric("Total Transactions", f"{df['transaction_id'].nunique():,}")
col3.metric("Unique Products", f"{df['product_description'].nunique():,}")
col4.metric("Avg Items per Receipt", f"{average_items:.3f}")

st.divider()

# CHART 1: TOP 10 PRODUCTS
st.subheader("1. Top 10 Most Purchased Products")

top_products = (
    df.groupby("product_description")["transaction_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .reset_index(name="Transactions")
)

fig1 = px.bar(
    top_products.sort_values("Transactions"),
    x="Transactions",
    y="product_description",
    orientation="h",
    title="Top 10 Most Purchased Products"
)

st.plotly_chart(fig1, width="stretch")

# CHART 2: BASKET SIZE
st.subheader("2. Number of Items per Receipt")

basket_size = df.groupby("transaction_id")[
    "product_description"
].nunique().reset_index(name="Number of Items")

fig2 = px.histogram(
    basket_size,
    x="Number of Items",
    nbins=20,
    title="Number of Items per Receipt"
)

st.plotly_chart(fig2, width="stretch")

# CHART 3: TRANSACTIONS BY DAY
st.subheader("3. Transactions by Day of the Week")

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

daily = (
    df.dropna(subset=["transaction_date"])
    .groupby(df["transaction_date"].dt.day_name())["transaction_id"]
    .nunique()
    .reindex(day_order)
    .reset_index()
)

daily.columns = ["Day", "Transactions"]

fig3 = px.bar(
    daily,
    x="Day",
    y="Transactions",
    title="Transactions by Day of the Week"
)

st.plotly_chart(fig3, width="stretch")

# CHART 4: TRANSACTIONS BY MONTH
st.subheader("4. Transactions by Month")

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly = (
    df.dropna(subset=["transaction_date"])
    .groupby(df["transaction_date"].dt.month_name())["transaction_id"]
    .nunique()
    .reindex(month_order)
    .dropna()
    .reset_index()
)

monthly.columns = ["Month", "Transactions"]

fig4 = px.bar(
    monthly,
    x="Month",
    y="Transactions",
    title="Transactions by Month"
)

st.plotly_chart(fig4, width="stretch")

st.success("EDA Analysis completed successfully!")
