import sys
from pathlib import Path

import plotly.express as px
import streamlit as st
from mlxtend.frequent_patterns import association_rules

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from utils import load_data, make_basket, run_apriori  # noqa: E402

BLUE, GRAY = "#2a78d6", "#a3a29c"

st.set_page_config(page_title="Association Rules", page_icon="🔗", layout="wide")
st.title("🔗 Association Rules")
st.write("Rules turn frequent item sets into advice: **if** a customer buys A, **then** they may also buy B.")


def to_text(products):
    return " AND ".join(sorted(products))


def short(name):
    """Shorter product names for the charts."""
    for old, new in [(" Security Camera - USA", ""), (" Learning Thermostat 3rd Gen-USA -", " Thermostat"),
                     ("Protect Smoke + CO White ", "Protect "), (" Alarm-USA", " Alarm"),
                     ("Google Laptop and Cell Phone Stickers", "Google Laptop Stickers"),
                     ("Android Sticker Sheet Ultra Removable", "Android Sticker Sheet")]:
        name = name.replace(old, new)
    return name


@st.cache_data
def get_rules(min_support):
    basket = make_basket(load_data())
    itemsets = run_apriori(basket, min_support=min_support)
    if (itemsets["size"] >= 2).sum() == 0:
        return None
    # threshold 0 = keep every rule, the sliders below do the filtering
    rules = association_rules(itemsets, metric="lift", min_threshold=0)
    rules["if_buy"] = rules["antecedents"].apply(to_text)
    rules["then_buy"] = rules["consequents"].apply(to_text)
    rules["transactions"] = (rules["support"] * len(basket)).round().astype(int)
    rules["rule"] = rules["if_buy"].apply(short) + " → " + rules["then_buy"].apply(short)
    return rules[["rule", "if_buy", "then_buy", "support", "confidence", "lift", "transactions"]]


with st.expander("What do support, confidence and lift mean?"):
    st.markdown(
        """
- **Support:** how many of all transactions contain both A and B.
- **Confidence:** of the transactions with A, how many also have B.
- **Lift:** how much more likely B becomes when A is bought.
  - Lift **above 1**: bought together more than by chance.
  - Lift **equal to 1**: no relation.
  - Lift **below 1**: bought together less than by chance.
        """
    )

# ---- Settings ----
st.subheader("Settings")
c1, c2, c3 = st.columns(3)
min_support = c1.slider("Minimum support", 0.002, 0.02, 0.003, 0.001, format="%.3f")
min_conf = c2.slider("Minimum confidence", 0.0, 0.5, 0.20, 0.05)
min_lift = c3.slider("Minimum lift", 0.0, 10.0, 1.2, 0.1)

try:
    with st.spinner("Making rules..."):
        rules = get_rules(min_support)
except Exception as exc:
    st.error(f"Could not load the data: {exc}")
    st.stop()

if rules is None:
    st.warning("No product pairs at this support. Move the support slider lower.")
    st.stop()

keep = (rules["confidence"] >= min_conf) & (rules["lift"] >= min_lift)
strong = rules[keep].sort_values(["lift", "confidence"], ascending=False)

c1, c2, c3, c4 = st.columns(4)
c1.metric("All rules", len(rules))
c2.metric("Rules after filter", len(strong))
c3.metric("Highest lift", f"{strong['lift'].max():.1f}" if len(strong) else "-")
c4.metric("Highest confidence", f"{strong['confidence'].max():.0%}" if len(strong) else "-")

if strong.empty:
    st.warning("No rules pass these filters. Try lower confidence or lift.")
    st.stop()

# ---- Top rules ----
st.subheader("Top rules by lift")
top = strong.head(12).sort_values("lift")
fig = px.bar(top, x="lift", y="rule", orientation="h", text_auto=".1f",
             hover_data={"confidence": ":.1%", "support": ":.4f", "transactions": True})
fig.update_traces(marker_color=BLUE, textposition="outside", cliponaxis=False)
fig.update_xaxes(range=[0, top["lift"].max() * 1.1])
fig.update_layout(yaxis_title="", xaxis_title="Lift", height=150 + 35 * len(top))
st.plotly_chart(fig, width="stretch")

# ---- All rules on one chart ----
st.subheader("Support vs confidence")
points = rules.assign(group=keep.map({True: "Passes the filter", False: "Filtered out"}))
fig = px.scatter(points, x="support", y="confidence", color="group", size="lift", hover_name="rule",
                 hover_data={"lift": ":.2f", "transactions": True, "group": False},
                 color_discrete_map={"Passes the filter": BLUE, "Filtered out": GRAY})
fig.update_layout(xaxis_title="Support", yaxis_title="Confidence", yaxis_tickformat=".0%", legend_title="")
st.plotly_chart(fig, width="stretch")
st.caption("Bigger circle = higher lift. The most common pairs (right side) are not the strongest rules.")

# ---- Table ----
st.subheader("Rules table")
table = strong.drop(columns="rule").rename(columns={
    "if_buy": "If customer buys", "then_buy": "Then may buy", "support": "Support",
    "confidence": "Confidence", "lift": "Lift", "transactions": "Transactions"})
st.dataframe(table, width="stretch", hide_index=True, column_config={
    "Support": st.column_config.NumberColumn(format="%.4f"),
    "Confidence": st.column_config.NumberColumn(format="%.3f"),
    "Lift": st.column_config.NumberColumn(format="%.2f")})
st.download_button("Download rules as CSV", table.to_csv(index=False).encode("utf-8"),
                   file_name="association_rules.csv", mime="text/csv")

# ---- Suggestions ----
st.subheader("Business suggestions")
st.markdown(
    """
*Based on support 0.003, confidence 0.20 and lift 1.2.*

1. **Sell stickers and decals as a pack.** They have the highest lift (about 10 to 15).
2. **Show the other Nest camera on each camera's page.** Indoor + Outdoor is the most common pair (693 transactions).
3. **Suggest the Google water bottle with the Sport Bag.** 24% of Sport Bag transactions also have it.
4. **Do not bundle the steel thermostat with one camera.** Their lift is below 1, so they are bought together less than by chance.
    """
)
