from pathlib import Path
import pandas as pd

CLEAN_PATH = Path("data/cleaned/sales_performance_cleaned.csv")


def test_cleaned_dataset():
  assert CLEAN_PATH.exists(), "Cleaned CSV file is missing"
  df = pd.read_csv(CLEAN_PATH)

  assert len(df) > 0, "Cleaned dataset is empty"
  assert df.duplicated().sum() == 0, "Duplicate rows remain in cleaned data"
  assert (
      df[[
          "Order_ID",
          "Order_Date",
          "Region",
          "Category",
          "Product_Name",
          "Sales_Amount",
      ]]
      .isnull()
      .sum()
      .sum()
      == 0
  ), "Nulls found in key columns"
  assert (
      df["Sales_Amount"] >= 0
  ).all(), "Negative Sales_Amount found after cleaning"
  assert (df["Quantity"] >= 0).all(), "Negative Quantity found after cleaning"
  print("ALL DATA QUALITY TESTS PASSED!")


if __name__ == "__main__":
  test_cleaned_dataset()
