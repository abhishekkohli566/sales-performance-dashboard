import pandas as pd
from pathlib import Path

CLEAN_PATH = Path("data/cleaned/sales_performance_cleaned.csv")

def run_eda_verification(clean_path: Path = CLEAN_PATH) -> None:
    df = pd.read_csv(clean_path)

    total_sales = df["Sales_Amount"].sum()
    total_profit = df["Profit"].sum()
    total_orders = len(df)
    aov = total_sales / total_orders if total_orders else 0.0
    margin_pct = (total_profit / total_sales * 100.0) if total_sales else 0.0

    print("=== CORE KPI SUMMARY ===")
    print(f"Total Orders   : {total_orders:,}")
    print(f"Total Sales    : {total_sales:,.2f}")
    print(f"Total Profit   : {total_profit:,.2f}")
    print(f"Profit Margin %: {margin_pct:.2f}%")
    print(f"Avg Order Value: {aov:,.2f}")

    print("\n=== TOP 10 PRODUCTS BY SALES ===")
    top_products = (
        df.groupby(["Product_Name", "Category"], as_index=False)
        .agg(
            Orders=("Order_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
        )
        .sort_values("Total_Sales", ascending=False)
        .head(10)
    )
    top_products["Rank"] = range(1, len(top_products) + 1)
    top_products = top_products[["Rank", "Product_Name", "Category", "Orders", "Total_Sales", "Total_Profit"]]
    print(top_products.to_string(index=False))

    print("\n=== REGIONAL PERFORMANCE ===")
    by_region = (
        df.groupby("Region", as_index=False)
        .agg(
            Orders=("Order_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
        )
        .sort_values("Total_Sales", ascending=False)
    )
    print(by_region.to_string(index=False))

    print("\n=== CATEGORY & SEGMENT SUMMARY ===")
    by_category = (
        df.groupby("Category", as_index=False)
        .agg(
            Orders=("Order_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
        )
        .sort_values("Total_Sales", ascending=False)
    )
    print(by_category.to_string(index=False))

    print("\n=== MONTHLY TREND (ALL MONTHS) ===")
    by_month = (
        df.groupby("Month_Name", as_index=False)
        .agg(
            Orders=("Order_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
        )
        .sort_values("Month_Name")
    )
    print(by_month.to_string(index=False))

if __name__ == "__main__":
    run_eda_verification()
