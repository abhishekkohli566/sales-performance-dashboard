from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Sales Performance Dashboard", layout="wide")

DATA_PATH = Path("data/cleaned/sales_performance_cleaned.csv")


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
  df = pd.read_csv(path)
  df["Order_Date"] = pd.to_datetime(df["Order_Date"])
  return df


st.title("Sales Performance Dashboard")
st.caption("End-to-End Retail & E-Commerce Analytics (Python + SQL + Streamlit)")

if not DATA_PATH.exists():
  st.error(
      "Cleaned dataset not found at data/cleaned/sales_performance_cleaned.csv."
      " Run python/01_data_cleaning.py first."
  )
  st.stop()

df = load_data(DATA_PATH)

# Slicers (Filters)
st.sidebar.header("Dashboard Filters")
regions = sorted(df["Region"].dropna().unique().tolist())
categories = sorted(df["Category"].dropna().unique().tolist())
months = sorted(df["Month_Name"].dropna().unique().tolist())

selected_regions = st.sidebar.multiselect("Region", regions, default=regions)
selected_categories = st.sidebar.multiselect(
    "Category", categories, default=categories
)
selected_months = st.sidebar.multiselect("Year-Month", months, default=months)

filtered = df[
    df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
    & df["Month_Name"].isin(selected_months)
].copy()

# 5 KPI Cards
total_sales = filtered["Sales_Amount"].sum()
total_profit = filtered["Profit"].sum()
total_orders = len(filtered)
aov = total_sales / total_orders if total_orders else 0.0
margin_pct = (total_profit / total_sales * 100.0) if total_sales else 0.0

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Sales", f"{total_sales:,.2f}")
c2.metric("Total Profit", f"{total_profit:,.2f}")
c3.metric("Profit Margin", f"{margin_pct:.2f}%")
c4.metric("Total Orders", f"{total_orders:,}")
c5.metric("Avg Order Value", f"{aov:,.2f}")

st.divider()

# Charts
col_left, col_right = st.columns(2)

with col_left:
  monthly_df = (
      filtered.groupby("Month_Name", as_index=False)
      .agg(Sales_Amount=("Sales_Amount", "sum"), Profit=("Profit", "sum"))
      .sort_values("Month_Name")
  )
  fig_trend = px.line(
      monthly_df,
      x="Month_Name",
      y=["Sales_Amount", "Profit"],
      markers=True,
      title="Monthly Sales & Profit Trend",
  )
  st.plotly_chart(fig_trend, use_container_width=True)

with col_right:
  region_df = (
      filtered.groupby("Region", as_index=False)
      .agg(Sales_Amount=("Sales_Amount", "sum"))
      .sort_values("Sales_Amount", ascending=False)
  )
  fig_reg = px.bar(
      region_df,
      x="Region",
      y="Sales_Amount",
      color="Region",
      title="Sales by Region",
  )
  st.plotly_chart(fig_reg, use_container_width=True)

st.subheader("Top 10 Products by Sales")
top10_df = (
    filtered.groupby(["Product_Name", "Category"], as_index=False)
    .agg(
        Orders=("Order_ID", "count"),
        Sales_Amount=("Sales_Amount", "sum"),
        Profit=("Profit", "sum"),
    )
    .sort_values("Sales_Amount", ascending=False)
    .head(10)
)
st.dataframe(top10_df, use_container_width=True)
