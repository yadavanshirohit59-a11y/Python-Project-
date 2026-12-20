# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 5
# Question: 5.1

import numpy as np
import pandas as pd

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1003, 1008],
    "Date": ["2026-01-05", "2026-01-07", "2026-01-09", "2026-01-12", "2026-01-15",
             "2026-01-18", "2026-01-21", "2026-01-23", "2026-01-26", "2026-01-28",
             "2026-02-01", "2026-02-04", "2026-02-06", "2026-02-09", "2026-02-12",
             "2026-01-09", "2026-01-23"],
    "Region": ["North", "South", "East", "West", "North", "South", np.nan, "West", "North",
               "East", "South", "West", "North", "East", "South", "East", "West"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 "Electronics", np.nan, "Clothing", "Grocery", "Electronics", "Clothing",
                 "Grocery", "Electronics", "Clothing", "Grocery", np.nan],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Oil", "Tablet", "Jacket",
                "Shoes", "Wheat", "Camera", "Dress", "Sugar", "Watch", "Cap", "Rice", "Jacket"],
    "Units_Sold": [5, 12, 40, 3, 10, 25, np.nan, 6, 8, 30, 4, 9, 35, np.nan, 15, 40, 6],
    "Unit_Price": [15000, 800, 60, 55000, 1500, 150, 20000, 3000, np.nan, 45, 30000, 1200,
                   50, 8000, 250, 60, 3000],
}
df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
print("Raw shape:", df.shape, "| duplicates:", df.duplicated().sum())
print("Missing values:\n", df.isna().sum())

df = df.drop_duplicates().reset_index(drop=True)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("\nAfter cleaning:", df.shape, "| missing:", int(df.isna().sum().sum()))

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]  # Series arithmetic (aligned by index)
df = df.set_index("Order_ID")

print("\nloc - Orders 1001 to 1004, selected columns:")
print(df.loc[1001:1004, ["Product", "Total_Sales"]])
print("\niloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4])
print("\nloc filter - Total_Sales > 100000:")
print(df.loc[df["Total_Sales"] > 100000, ["Region", "Product", "Total_Sales"]])

print("\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\ndescribe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
df.to_csv("cleaned_sales.csv")
