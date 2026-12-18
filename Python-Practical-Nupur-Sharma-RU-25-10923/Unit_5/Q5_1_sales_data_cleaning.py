# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

data = [
    ["O101", "2026-12-01", "North", "Electronics", "Mouse", 2, 500],
    ["O102", "2026-12-02", "South", "Clothing", "Shirt", 3, 800],
    ["O103", "2026-12-03", "East", "Electronics", "Keyboard", 1, 1200],
    ["O104", "2026-12-04", "West", "Books", "Python Book", 2, 450],
    ["O105", "2026-12-05", "North", "Clothing", "Jeans", 1, 1500],
    ["O106", "2026-12-06", "South", "Books", "Novel", 4, 300],
    ["O107", "2026-12-07", "East", "Electronics", "Monitor", 1, 7000],
    ["O108", "2026-12-08", "West", "Clothing", "Jacket", 2, 2200],
    ["O109", "2026-12-09", "North", "Books", "Notebook", 5, 100],
    ["O110", "2026-12-10", "South", "Electronics", "Headphones", 2, 1800],
    ["O111", "2026-12-11", "East", "Clothing", "Shoes", 1, 2500],
    ["O112", "2026-12-12", "West", "Books", "Dictionary", 2, 650],
    ["O113", "2026-12-13", "North", "Electronics", "USB Drive", 3, 400],
    ["O114", "2026-12-14", "South", "Clothing", "T-shirt", 4, 500],
    ["O115", "2026-12-15", "East", "Books", "Workbook", 2, 350],
    ["O115", "2026-12-15", "East", "Books", "Workbook", 2, 350],
    ["O103", "2026-12-03", "East", "Electronics", "Keyboard", 1, 1200]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

# Add intentional missing values for cleaning practice.
df.loc[2, "Units_Sold"] = None
df.loc[7, "Region"] = None
df.loc[10, "Unit_Price"] = None

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nMissing values before cleaning:\n", df.isna().sum())

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

# Series arithmetic and index alignment.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nFiltered with loc (sales >= 1000):")
print(df.loc[df["Total_Sales"] >= 1000, ["Order_ID", "Region", "Total_Sales"]])
print("\nFirst five rows with iloc:")
print(df.iloc[:5])

print("\n--- SUMMARY BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- SUMMARY BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())

# Save the cleaned dataset for submission.
df.to_csv(Path(__file__).resolve().parent / "cleaned_sales_data.csv", index=False)
