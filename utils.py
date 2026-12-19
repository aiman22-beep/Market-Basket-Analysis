"""Shared helper functions for the Market Basket Analysis project.

Written by Mahnoor (Apriori part). Other members can import these:

    from utils import load_data, make_basket, run_apriori

Please ask Mahnoor before changing this file.
"""
from pathlib import Path

import pandas as pd
from mlxtend.frequent_patterns import apriori

ROOT = Path(__file__).resolve().parent
CLEANED_PATH = ROOT / "outputs" / "cleaned_transactions.csv"

# Column names agreed by the team
TRANSACTION_COL = "transaction_id"
ITEM_COL = "product_description"


def load_data(path=CLEANED_PATH):
    """Load Aimen's cleaned transaction file."""
    df = pd.read_csv(path, low_memory=False)
    df.columns = [str(c).strip().lower() for c in df.columns]
    return df


def make_basket(df):
    """Turn transaction rows into a basket table.

    One row per transaction, one column per product.
    True  = the product is in that transaction
    False = it is not
    """
    data = df[[TRANSACTION_COL, ITEM_COL]].dropna()
    basket = pd.crosstab(data[TRANSACTION_COL], data[ITEM_COL]).astype(bool)
    return basket


def run_apriori(basket, min_support=0.003, max_len=None):
    """Find frequent item sets with the Apriori algorithm.

    min_support: the smallest share of transactions an item set must appear in
                 (0.003 = 0.3% of all transactions).
    max_len:     the largest item set size to look for (None = no limit).

    Returns a table with:
        support   - share of transactions that contain the item set
        itemsets  - the products (a frozenset, ready for association_rules)
        size      - number of products in the item set
        items     - the products as readable text
        count     - number of transactions that contain the item set
    """
    itemsets = apriori(basket, min_support=min_support, use_colnames=True, max_len=max_len)
    itemsets["size"] = itemsets["itemsets"].apply(len)
    itemsets["items"] = itemsets["itemsets"].apply(lambda s: " + ".join(sorted(s)))
    itemsets["count"] = (itemsets["support"] * len(basket)).round().astype(int)
    itemsets = itemsets.sort_values(["size", "support"], ascending=[True, False])
    return itemsets.reset_index(drop=True)
