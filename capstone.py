# Capstone Project Module 16
# ISM2411 Business Data Analysis Capstone
#
# Author: Edwin Ross
# Date: 2024-06-05

import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD DATA ----------

df = pd.read_csv("data/retail_sales.csv")

print("Original Dataset")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDataset Shape")
print(df.shape)

# 2. CLEAN DATA. ----------

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Convert order date to datetime
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")

# Convert unit price to numeric
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

# Remove rows with missing order dates
df = df.dropna(subset=["order_date"])

# Remove duplicate rows
df = df.drop_duplicates()

# Clean product categories
df["product_category"] = df["product_category"].str.strip().str.title()
df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})

# Fill missing regions
df["region"] = df["region"].fillna("Unknown")

# Replace unusually high quantities with missing values
df.loc[df["quantity_sold"] > 100, "quantity_sold"] = pd.NA

# Fill missing quantities with the median
median_quantity = df["quantity_sold"].median()
df["quantity_sold"] = df["quantity_sold"].fillna(median_quantity)

print("\nData After Cleaning")
print(df.info())
print("\nMissing Values After Cleaning")
print(df.isnull().sum())


# 3. DERIVED COLUMNS ----------

# Calculate revenue
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Extract month from order date
df["month"] = df["order_date"].dt.month

print("\nData With Derived Columns")
print(df.head())

print("\nRevenue Summary")
print(df["revenue"].describe())

# 4. DESCRIPTIVE SUMMARY ----------

print("\nOverall Sales Summary")
print(df[["unit_price", "quantity_sold", "revenue"]].describe())

print("\nRevenue by Product Category")
print(df.groupby("product_category")["revenue"].sum().sort_values(ascending=False))

print("\nRevenue by Region")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

print("\nRevenue by Customer Segment")
print(df.groupby("customer_segment")["revenue"].sum().sort_values(ascending=False))

