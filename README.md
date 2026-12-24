<div align="center">

# 🛒 Market Basket Analysis using Apriori

**Finding which products customers buy together, and turning it into business advice.**

[![Live App](https://img.shields.io/badge/Live%20App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://market-basket-analysis-zzc2dmibzbkpaaf3ycuxtd.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![mlxtend](https://img.shields.io/badge/mlxtend-Apriori-2a78d6)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)

### 🔗 [Open the live app](https://market-basket-analysis-zzc2dmibzbkpaaf3ycuxtd.streamlit.app/)

*Data Mining Project · Institute of Space Technology (IST) · DS-01*

</div>

---

## 📌 About the Project

**Market Basket Analysis** finds products that are often bought **together**.
For example, if many customers who buy a security camera also buy a second camera, a store can show them together, offer a bundle, or recommend one when the other is added to the cart.

We used the **Apriori algorithm** to find frequent item sets, then turned them into **association rules** like:

> **If** a customer buys *Android Sticker Sheet* → **then** they are **14.6× more likely** to also buy *Google Laptop Stickers*.

The whole project is deployed as an interactive **Streamlit** web app.

---

## ✨ Features

| Page | What it does |
|---|---|
| 🏠 **Home** | Project overview |
| 📊 **Data** | Browse the cleaned transactions, filter by location and product, summary charts |
| 📈 **EDA** | Top products, items per receipt, busiest days and months |
| 🧺 **Apriori** | Find frequent item sets live with a **support slider** |
| 🔗 **Rules** | Association rules with **confidence and lift sliders**, charts and business suggestions |
| 🛍️ **Recommender** | Pick a product → see what customers also buy |

---

## 🔄 How It Works

```mermaid
flowchart LR
    A[Raw transactions] --> B[Data cleaning]
    B --> C[EDA]
    B --> D[Basket table]
    D --> E[Apriori<br/>frequent item sets]
    E --> F[Association rules<br/>support · confidence · lift]
    F --> G[Recommender]
    F --> H[Business suggestions]
```

1. **Clean** the data: remove rows with no transaction or product, fill missing coupon values, fix column names and dates.
2. **Explore** it: which products sell most, how many items per receipt, which days and months are busiest.
3. **Basket table**: one row per transaction, one column per product (True = bought).
4. **Apriori** finds groups of products that appear together often enough (minimum support).
5. **Rules** are made from those groups and filtered by **confidence** and **lift**.
6. The **recommender** uses the strong rules to suggest products.

---

## 📐 Key Terms

| Term | Meaning | Example |
|---|---|---|
| **Support** | How often a group appears in all transactions | 0.003 = in 0.3% of transactions |
| **Confidence** | Of the transactions with A, how many also have B | 47% of Android Sticker Sheet buyers also buy Laptop Stickers |
| **Lift** | How much more likely B is when A is bought | > 1 = real link · 1 = no link · < 1 = rarely together |

---

## 📊 Dataset

Online retail transactions from **2019** (Google and Nest merchandise), across 5 US locations.

| | Count |
|---|---|
| Transaction rows | **52,924** |
| Unique transactions | **25,061** |
| Unique products | **404** |

> ⚠️ About **60% of transactions contain only 1 product**, so a low minimum support (**0.003**) was needed to find meaningful pairs.

---

## 🏆 Results

| Step | Result |
|---|---|
| Frequent item sets (support ≥ 0.003) | **174** (150 singles, 23 pairs, 1 group of 3) |
| Association rules | **52** |
| Strong rules (confidence ≥ 0.20, lift ≥ 1.2) | **12** |
| Highest lift | **14.6** |
| Highest confidence | **47%** |

### 💡 Business Suggestions

1. **Sell stickers and decals as a pack.** They have the highest lift (about 10 to 15).
2. **Show the other Nest camera on each camera's page.** Indoor + Outdoor is the most common pair (693 transactions).
3. **Suggest the Google water bottle with the Sport Bag.** 24% of Sport Bag transactions also include it.
4. **Don't bundle the steel thermostat with a camera.** Their lift is below 1, so they are bought together *less* than by chance.

---

## 📁 Project Structure

```
Market-Basket-Analysis/
├── app.py                         # Home page
├── utils.py                       # Shared functions: load_data, make_basket, run_apriori
├── requirements.txt
├── dataset/
│   └── file.csv                   # Original data
├── outputs/
│   ├── cleaned_transactions.csv   # Cleaned data
│   ├── frequent_itemsets.csv      # Apriori results
│   └── association_rules.csv      # Rules
├── notebooks/
│   ├── Market_Basket_Analysis.ipynb   # 1. Data cleaning
│   ├── 2_EDA_Analysis.ipynb           # 2. EDA
│   ├── 3_apriori.ipynb                # 3. Apriori
│   └── 4_rules.ipynb                  # 4. Association rules
└── pages/
    ├── 1_Data.py
    ├── 2_EDA.py
    ├── 3_Apriori.py
    ├── 4_Rules.py
    └── 5_Recommender.py
```

---

## 🚀 Run It Locally

```bash
# 1. Download the project
git clone https://github.com/aiman22-beep/Market-Basket-Analysis.git
cd Market-Basket-Analysis

# 2. Install the libraries
pip install -r requirements.txt

# 3. Start the app
python -m streamlit run app.py
```

Then open **http://localhost:8501** in your browser.

### 🌐 Live App

[Open Market Basket Analysis Live App](https://market-basket-analysis-zzc2dmibzbkpaaf3ycuxtd.streamlit.app/)

---

## 🛠️ Tech Stack

- **Python**: Pandas, NumPy
- **mlxtend**: Apriori, association rules, FP-Growth (for comparison)
- **Plotly and Matplotlib**: charts
- **Streamlit**: web app and deployment (Streamlit Community Cloud)
- **Jupyter Notebook**: analysis

---

## 👥 Team

| Member | Role |
|---|---|
| **Aiman** · [@aiman22-beep](https://github.com/aiman22-beep) | Data cleaning, Data page, Streamlit setup and deployment |
| **Nibtahil Sohail** · [@Nibtahilsohail](https://github.com/Nibtahilsohail) | EDA, EDA page, Recommender |
| **Mahnoor Javed** · [@Mahnoorjaved936](https://github.com/Mahnoorjaved936) | Basket table, Apriori algorithm, Apriori page |
| **Eeman e Fatima** · [@eemanefatimaawan567-glitch](https://github.com/eemanefatimaawan567-glitch) | Association rules, Rules page, business suggestions |

---

<div align="center">

Made with ❤️ for the **Data Mining** course at **IST**

</div>
