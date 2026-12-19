import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Transaction Data", page_icon="📊", layout="wide")
st.title("📊 Transaction Data")
st.write("Explore the cleaned transaction records and basic purchasing summaries.")

ROOT = Path(__file__).resolve().parents[1]
CLEANED_PATH = ROOT / "outputs" / "cleaned_transactions.csv"
RAW_PATH = ROOT / "dataset" / "file.csv"

@st.cache_data
def load_data():
    path = CLEANED_PATH if CLEANED_PATH.exists() else RAW_PATH
    if not path.exists():
        raise FileNotFoundError(
            "Dataset not found. Expected outputs/cleaned_transactions.csv "
            "or dataset/file.csv."
        )
    data = pd.read_csv(path, low_memory=False)
    data.columns = [str(c).strip().lower() for c in data.columns]
    return data, path.name

try:
    df, source_name = load_data()
except Exception as exc:
    st.error(str(exc))
    st.stop()

required = {"transaction_id", "product_description"}
missing = required.difference(df.columns)
if missing:
    st.error("Required columns missing: " + ", ".join(sorted(missing)))
    st.stop()

st.caption(f"Loaded: {source_name} · {len(df):,} transaction-line records")

c1, c2, c3 = st.columns(3)
c1.metric("Transaction lines", f"{len(df):,}")
c2.metric("Unique transactions", f"{df['transaction_id'].nunique():,}")
c3.metric("Unique products", f"{df['product_description'].nunique():,}")

filtered = df.copy()
with st.sidebar:
    st.header("Filters")
    if "location" in filtered.columns:
        locations = sorted(filtered["location"].dropna().astype(str).unique())
        chosen_locations = st.multiselect("Location", locations, default=locations)
        if chosen_locations:
            filtered = filtered[filtered["location"].astype(str).isin(chosen_locations)]
    products = sorted(filtered["product_description"].dropna().astype(str).unique())
    chosen_products = st.multiselect("Product", products)
    if chosen_products:
        filtered = filtered[filtered["product_description"].astype(str).isin(chosen_products)]

st.subheader("Top products by transaction count")
top_products = (
    filtered.groupby("product_description")["transaction_id"]
    .nunique().sort_values(ascending=False).head(10).sort_values()
    .rename("Transactions").reset_index()
)
if not top_products.empty:
    fig = px.bar(
        top_products, x="Transactions", y="product_description",
        orientation="h", title="Top 10 products"
    )
    fig.update_layout(yaxis_title="Product", xaxis_title="Number of transactions")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No products match the selected filters.")

if "transaction_id" in filtered.columns:
    basket_sizes = filtered.groupby("transaction_id")["product_description"].nunique()
    st.subheader("Basket size distribution")
    hist = px.histogram(
        basket_sizes.reset_index(name="distinct_products"),
        x="distinct_products", nbins=20,
        labels={"distinct_products": "Distinct products per transaction"},
        title="Number of distinct products in each basket"
    )
    st.plotly_chart(hist, use_container_width=True)

st.subheader("Transaction records")
st.dataframe(filtered.head(1000), use_container_width=True, hide_index=True)
st.caption("Showing up to the first 1,000 filtered rows.")
