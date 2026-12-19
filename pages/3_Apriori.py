import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from utils import load_data, make_basket, run_apriori  # noqa: E402

st.set_page_config(page_title="Apriori", page_icon="🧺", layout="wide")
st.title("🧺 Frequent Item Sets (Apriori)")
st.write(
    "Apriori finds groups of products that are often bought **together** in the same transaction. "
    "Move the slider to change how common a group must be."
)


@st.cache_data
def get_basket():
    return make_basket(load_data())


@st.cache_data
def get_itemsets(min_support, max_len):
    return run_apriori(get_basket(), min_support=min_support, max_len=max_len)


try:
    basket = get_basket()
except Exception as exc:
    st.error(f"Could not load the data: {exc}")
    st.stop()

with st.expander("How does Apriori work? (simple explanation)"):
    st.markdown(
        """
1. **Basket table:** each row is one transaction, each column is one product (True = bought).
2. **Support** = how often a group appears.
   Example: support 0.003 means the group is in 0.3% of all transactions.
3. Apriori first finds **single** products above the minimum support,
   then builds **pairs** only from those, then **groups of 3**, and so on.
4. **Key idea:** if a group is rare, any bigger group containing it is also rare,
   so Apriori skips it. This makes it fast.
        """
    )

# ---- Settings ----
st.subheader("Settings")
c1, c2 = st.columns(2)
min_support = c1.slider(
    "Minimum support",
    min_value=0.001, max_value=0.05, value=0.003, step=0.001, format="%.3f",
    help="Lower = more item sets (slower). Most transactions here have only 1 product, "
         "so small values work best.",
)
max_len = c2.selectbox("Biggest group size", [2, 3, 4], index=1)

with st.spinner("Running Apriori..."):
    itemsets = get_itemsets(min_support, max_len)

# ---- Summary ----
c1, c2, c3, c4 = st.columns(4)
c1.metric("Transactions", f"{basket.shape[0]:,}")
c2.metric("Products", f"{basket.shape[1]:,}")
c3.metric("Frequent item sets", f"{len(itemsets):,}")
c4.metric("Groups of 2+ products", f"{(itemsets['size'] >= 2).sum():,}")

if itemsets.empty:
    st.warning("No item sets found. Try a lower minimum support.")
    st.stop()

# ---- How many item sets of each size ----
size_counts = itemsets["size"].value_counts().sort_index().reset_index()
size_counts.columns = ["Group size", "Number of item sets"]
fig = px.bar(size_counts, x="Group size", y="Number of item sets", text="Number of item sets",
             title="Frequent item sets by size")
fig.update_xaxes(dtick=1)
st.plotly_chart(fig, width="stretch")

# ---- Top groups bought together ----
groups = itemsets[itemsets["size"] >= 2].sort_values("support", ascending=False)
st.subheader("Products most often bought together")
if groups.empty:
    st.info("No groups of 2+ products at this support. Move the slider lower.")
else:
    top_n = st.slider("How many to show", 5, 30, 10)
    top = groups.head(top_n).sort_values("support")
    fig = px.bar(top, x="support", y="items", orientation="h",
                 hover_data=["count"], title=f"Top {min(top_n, len(groups))} groups by support")
    fig.update_layout(yaxis_title="", xaxis_title="Support", height=150 + 35 * len(top))
    st.plotly_chart(fig, width="stretch")

# ---- Full table ----
st.subheader("All frequent item sets")
sizes = sorted(itemsets["size"].unique())
chosen = st.multiselect("Show group sizes", sizes, default=sizes)
table = itemsets[itemsets["size"].isin(chosen)][["items", "size", "support", "count"]]
table = table.rename(columns={"items": "Item set", "size": "Size",
                              "support": "Support", "count": "Transactions"})
st.dataframe(table, width="stretch", hide_index=True,
             column_config={"Support": st.column_config.NumberColumn(format="%.4f")})

st.download_button(
    "Download item sets as CSV",
    table.to_csv(index=False).encode("utf-8"),
    file_name=f"frequent_itemsets_support_{min_support:.3f}.csv",
    mime="text/csv",
)
