
import streamlit as st
import pandas as pd
from pathlib import Path

# Page settings
st.set_page_config(
    page_title="Product Recommender",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Product Recommendation System")
st.write("Select a product to discover what customers also buy.")

# Locate project files
ROOT = Path(__file__).resolve().parents[1]
RULES_PATH = ROOT / "outputs" / "association_rules.csv"

# Load association rules
@st.cache_data
def load_rules():
    rules = pd.read_csv(RULES_PATH)
    rules.columns = rules.columns.str.strip().str.lower()
    return rules

try:
    rules = load_rules()
except Exception as e:
    st.error(f"Could not load association rules: {e}")
    st.stop()

# Check required columns
required_columns = {"if_buy", "then_buy", "confidence", "lift", "support", "strong"}

if not required_columns.issubset(rules.columns):
    st.error("Association rules file is missing required columns.")
    st.stop()

# Product selection
st.subheader("Choose a Product")

products = sorted(rules["if_buy"].dropna().unique())

selected_product = st.selectbox(
    "If a customer buys:",
    products
)

# Recommendation settings
min_confidence = st.slider(
    "Minimum Confidence (%)",
    min_value=0,
    max_value=100,
    value=10
)

# Find recommendations
recommendations = rules[
    (rules["if_buy"] == selected_product) &
    (rules["confidence"] >= min_confidence / 100)
].copy()

# Remove repeated recommendations and sort
recommendations = (
    recommendations
    .sort_values(
        by=["strong", "confidence", "lift"],
        ascending=[False, False, False]
    )
    .drop_duplicates(subset=["then_buy"])
)

st.divider()

st.subheader("Recommended Products")

if not recommendations.empty:

    st.success(f"Found {len(recommendations)} recommendations!")

    for _, row in recommendations.iterrows():

        with st.container(border=True):
            st.markdown(f"### 🛒 {row['then_buy']}")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Confidence",
                f"{row['confidence'] * 100:.2f}%"
            )

            col2.metric(
                "Lift",
                f"{row['lift']:.2f}"
            )

            col3.metric(
                "Transactions",
                f"{int(row['transactions']):,}"
            )

            if row["strong"]:
                st.success("Strong Association Rule")
            else:
                st.info("Association Rule")

else:
    st.warning("No recommendations found. Try lowering the confidence slider.")

st.caption("Recommendations are generated using Apriori association rules.")
