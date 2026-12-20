import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Market Basket Analysis", page_icon="🛒", layout="wide")

st.title("🛒 Market Basket Analysis")
st.subheader("Retail Transaction Insights")
st.write(
    "Explore retail transactions, discover purchasing patterns, generate association "
    "rules, and view product recommendations."
)

root = Path(__file__).resolve().parent
cleaned_file = root / "outputs" / "cleaned_transactions.csv"
raw_file = root / "dataset" / "file.csv"

if cleaned_file.exists():
    st.success("Cleaned transaction dataset is available.")
    st.caption(f"Data source: {cleaned_file.relative_to(root)}")
elif raw_file.exists():
    st.info("The cleaned output is not present yet. The Data page will use the source CSV.")
else:
    st.warning("Dataset not found. Add dataset/file.csv or outputs/cleaned_transactions.csv.")

st.markdown("### Project pages")
st.markdown(
    "- **Data:** browse transaction records and view dataset summary information.\n"
    "- **EDA:** explore distributions, trends, and patterns in the transaction data.\n"
    "- **Apriori:** generate frequent itemsets using the Apriori algorithm.\n"
    "- **Rules:** inspect association rules and their support, confidence, and lift.\n"
    "- **Recommender:** explore product recommendations based on association rules."
)
st.info("Use the page navigation in the sidebar to open any of the five project pages.")
