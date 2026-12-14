import pandas as pd
import numpy as np
from pathlib import Path

RAW_PATH = Path("data/raw/sales_performance_raw_data.csv")
CLEAN_PATH = Path("data/cleaned/sales_performance_cleaned.csv")

def clean_sales_data(raw_path: Path = RAW_PATH, clean_path: Path = CLEAN_PATH) -> pd.DataFrame:
    df = pd.read_csv(raw_path)
    initial_rows = len(df)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates().copy()
    after_dedup_rows = len(df)

    # 2. Standardize Order_Date to YYYY-MM-DD
    parsed_dates = pd.to_datetime(df["Order_Date"], format="mixed", errors="coerce")
    mask_dmy = df["Order_Date"].astype(str).str.match(r"^\d{2}-\d{2}-\d{4}$")
    parsed_dates.loc[mask_dmy] = pd.to_datetime(df.loc[mask_dmy, "Order_Date"], format="%d-%m-%Y", errors="coerce")
    df["Order_Date"] = parsed_dates.dt.strftime("%Y-%m-%d")
    df = df.dropna(subset=["Order_Date"]).copy()

    # 3. Clean categorical missing values
    df["Region"] = df["Region"].fillna("Unknown")
    df["Product_Name"] = df["Product_Name"].fillna("Unspecified Product")

    # 4. Flag and normalize negative quantities / sales amounts (returns / reversals)
    df["Is_Return"] = (df["Quantity"] < 0) | (df["Sales_Amount"] < 0)
    df["Quantity"] = df["Quantity"].abs()
    df["Sales_Amount"] = df["Sales_Amount"].abs()
    df["Profit"] = df["Profit"].abs()

    # 5. Impute missing Sales_Amount and Profit
    recalculated_sales = (df["Unit_Price"] * df["Quantity"] * (1 - df["Discount_Pct"] / 100.0)).round(2)
    df["Sales_Amount"] = df["Sales_Amount"].fillna(recalculated_sales)
    df["Profit"] = df["Profit"].fillna((df["Sales_Amount"] * 0.25).round(2))

    # 6. Add calendar helper columns
    dt = pd.to_datetime(df["Order_Date"])
    df["Year"] = dt.dt.year
    df["Month"] = dt.dt.month
    df["Month_Name"] = dt.dt.strftime("%Y-%m")

    clean_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(clean_path, index=False)

    print(f"Initial rows: {initial_rows}")
    print(f"After deduplication: {after_dedup_rows} (removed {initial_rows - after_dedup_rows})")
    print(f"Final cleaned rows: {len(df)}")
    print(f"Return rows flagged: {int(df['Is_Return'].sum())}")
    print(f"Total cleaned sales: {df['Sales_Amount'].sum():,.2f}")
    return df

if __name__ == "__main__":
    clean_sales_data()
