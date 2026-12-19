import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Market Basket Analysis", page_icon="🛒", layout="wide")

st.title("🛒 Market Basket Analysis")
st.subheader("Retail Transaction Insights")
st.write(
    "Explore the prepared transaction dataset and understand customer purchasing "
    "patterns. The Data page provides filters, summary metrics, and visualizations."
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

st.markdown("### Project sections")
st.markdown(
    "- **Data:** inspect transactions, filter products and locations, and view charts.\n"
    "- **Mining and association rules:** add the team's Apriori results here when they are ready."
)
st.info("Use the page navigation in the sidebar to open the Data page.")
