import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="E-Commerce Dashboard", layout="wide")

# -------------------------
# Custom CSS (IMPORTANT)
# -------------------------
st.markdown("""
<style>
/* KPI Cards */
.kpi-card {
    background-color: #161B22;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0 0 10px rgba(0,0,0,0.5);
}
.kpi-title {
    color: #B0B0B0;
    font-size: 14px;
}
.kpi-value {
    font-size: 28px;
    font-weight: bold;
    color: #00C6FF;
}

/* Highlight Cards */
.highlight-green {
    background: linear-gradient(90deg, #0f5132, #198754);
    padding: 12px;
    border-radius: 10px;
    color: white;
}
.highlight-blue {
    background: linear-gradient(90deg, #0d3b66, #3a86ff);
    padding: 12px;
    border-radius: 10px;
    color: white;
}
.highlight-yellow {
    background: linear-gradient(90deg, #6c5a00, #f4d03f);
    padding: 12px;
    border-radius: 10px;
    color: black;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Load Data
# -------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/ecommerce_cleaned.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df

df = load_data()

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.title("📌 Filters")

regions = st.sidebar.multiselect("Region", df["Region"].unique(), df["Region"].unique())
categories = st.sidebar.multiselect("Category", df["Category"].unique(), df["Category"].unique())
years = st.sidebar.multiselect("Year", df["Year"].unique(), df["Year"].unique())

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Year"].isin(years))
]

if filtered_df.empty:
    st.warning("No data available")
    st.stop()

# -------------------------
# Header
# -------------------------
st.markdown("## 📊 E-Commerce Sales Dashboard")
st.caption("Interactive analysis of sales, profit, and performance")

# -------------------------
# KPI Cards
# -------------------------
sales = filtered_df["Sales"].sum()
profit = filtered_df["Profit"].sum()
orders = filtered_df["Order ID"].nunique()
qty = filtered_df["Quantity"].sum()

k1, k2, k3, k4 = st.columns(4)

k1.markdown(f"<div class='kpi-card'><div class='kpi-title'>Total Sales</div><div class='kpi-value'>${sales:,.0f}</div></div>", unsafe_allow_html=True)
k2.markdown(f"<div class='kpi-card'><div class='kpi-title'>Total Profit</div><div class='kpi-value'>${profit:,.0f}</div></div>", unsafe_allow_html=True)
k3.markdown(f"<div class='kpi-card'><div class='kpi-title'>Orders</div><div class='kpi-value'>{orders}</div></div>", unsafe_allow_html=True)
k4.markdown(f"<div class='kpi-card'><div class='kpi-title'>Quantity</div><div class='kpi-value'>{qty}</div></div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------
# Main Trend
# -------------------------
monthly = filtered_df.groupby("YearMonth")["Sales"].sum().reset_index().sort_values("YearMonth")

fig_main = px.line(
    monthly,
    x="YearMonth",
    y="Sales",
    markers=True,
    template="plotly_dark",
    color_discrete_sequence=["#00C6FF"]
)
fig_main.update_layout(height=320, margin=dict(l=10,r=10,t=30,b=10))

st.plotly_chart(fig_main, use_container_width=True)

# -------------------------
# Row 1
# -------------------------
c1, c2 = st.columns(2)

with c1:
    cat_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
    fig1 = px.bar(cat_sales, x="Category", y="Sales",
                  color_discrete_sequence=["#4cc9f0"],
                  template="plotly_dark")
    fig1.update_layout(height=260, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    region_sales = filtered_df.groupby("Region")["Sales"].sum().reset_index()
    fig2 = px.bar(region_sales, x="Region", y="Sales",
                  color_discrete_sequence=["#4361ee"],
                  template="plotly_dark")
    fig2.update_layout(height=260, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# Row 2
# -------------------------
c3, c4 = st.columns(2)

with c3:
    cat_profit = filtered_df.groupby("Category")["Profit"].sum().reset_index()
    fig3 = px.bar(cat_profit, x="Category", y="Profit",
                  color_discrete_sequence=["#06d6a0"],
                  template="plotly_dark")
    fig3.update_layout(height=260, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    region_profit = filtered_df.groupby("Region")["Profit"].sum().reset_index()
    fig4 = px.bar(region_profit, x="Region", y="Profit",
                  color_discrete_sequence=["#f72585"],
                  template="plotly_dark")
    fig4.update_layout(height=260, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig4, use_container_width=True)

# -------------------------
# Row 3
# -------------------------
c5, c6 = st.columns([1.2, 0.8])

with c5:
    top_products = filtered_df.groupby("Product Name")["Sales"].sum().nlargest(7).reset_index()
    fig5 = px.bar(top_products, x="Sales", y="Product Name",
                  orientation="h",
                  color="Sales",
                  color_continuous_scale="Blues",
                  template="plotly_dark")
    fig5.update_layout(height=320, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    fig6 = px.scatter(filtered_df, x="Sales", y="Profit",
                      color="Category",
                      size="Quantity",
                      template="plotly_dark")
    fig6.update_layout(height=320, margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig6, use_container_width=True)

# -------------------------
# Bottom Section
# -------------------------
b1, b2 = st.columns([1.1, 0.9])

with b1:
    trend = filtered_df.groupby("YearMonth")["Sales"].sum().reset_index()
    trend["i"] = range(len(trend))

    z = np.polyfit(trend["i"], trend["Sales"], 1)
    p = np.poly1d(z)
    trend["Trend"] = p(trend["i"])

    fig7 = go.Figure()
    fig7.add_trace(go.Scatter(x=trend["YearMonth"], y=trend["Sales"], mode='lines+markers', line=dict(color="#00C6FF")))
    fig7.add_trace(go.Scatter(x=trend["YearMonth"], y=trend["Trend"], mode='lines', line=dict(dash="dash", color="#ff4d6d")))
    fig7.update_layout(template="plotly_dark", height=300, margin=dict(l=10,r=10,t=30,b=10))

    st.plotly_chart(fig7, use_container_width=True)

with b2:
    best_region = filtered_df.groupby("Region")["Sales"].sum().idxmax()
    best_category = filtered_df.groupby("Category")["Sales"].sum().idxmax()
    best_product = filtered_df.groupby("Product Name")["Sales"].sum().idxmax()

    st.markdown(f"<div class='highlight-green'>Top Region: {best_region}</div>", unsafe_allow_html=True)
    st.markdown(f"<br><div class='highlight-blue'>Top Category: {best_category}</div>", unsafe_allow_html=True)
    st.markdown(f"<br><div class='highlight-yellow'>Top Product: {best_product}</div>", unsafe_allow_html=True)

# -------------------------
# Data Table
# -------------------------
with st.expander("View Data"):
    st.dataframe(filtered_df[["Order Date","Category","Region","Sales","Profit"]])