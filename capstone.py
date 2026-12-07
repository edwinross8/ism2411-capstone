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

# 5. BUSINESS QUESTION 1 ----------
# Which product category generates the most revenue,
# and is that category consistently strongest across regions?

revenue_by_category_region = (
    df.groupby(["product_category", "region"])["revenue"]
    .sum()
    .unstack()
)

print("\nBusiness Question 1: Revenue by Product Category and Region")
print(revenue_by_category_region)

print("\nTotal Revenue by Product Category")
print(revenue_by_category_region.sum(axis=1).sort_values(ascending=False))

# Create chart for #5.
revenue_by_category_region[["East", "North", "South", "West"]].plot(
    kind="bar",
    figsize=(12, 6),
    color=["#006747", "#CFC493", "#009374", "#80B0A6"]
)

plt.title("Revenue by Product Category Across Regions")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Region")
plt.tight_layout()

plt.savefig("charts/revenue_by_category_region.png", dpi=300, bbox_inches="tight")
plt.show()




# 6. BUSINESS QUESTION 2

# Which region generates the lowest revenue,
# and is its underperformance associated with lower
# sales volume or lower average transaction value?

regional_performance = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    transaction_count=("revenue", "count"),
    average_transaction_value=("revenue", "mean")
)

print("\nBusiness Question 2: Regional Performance")
print(regional_performance.sort_values("total_revenue"))

# Create chart for Section 6
regional_performance.loc[
    ["East", "North", "West", "South"], ["total_revenue"]
].sort_values("total_revenue").plot(
    kind="bar",
    figsize=(10, 6),
    legend=False
)

plt.gca().patches[0].set_facecolor("#CFC493")
plt.gca().patches[1].set_facecolor("#80B0A6")
plt.gca().patches[2].set_facecolor("#009374")
plt.gca().patches[3].set_facecolor("#006747")

plt.title("Total Revenue by Region")
plt.xlabel("Region", labelpad=15)
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("charts/revenue_by_region.png", dpi=300, bbox_inches="tight")
plt.show()




# 7. BUSINESS QUESTION 3 

# How does revenue fluctuate throughout the year,
# which months perform above or below the monthly average,
# and are there unusual changes worth investigating?

# Calculate total revenue for each month
monthly_revenue = df.groupby("month")["revenue"].sum()

# Include all 12 months
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

# Calculate average monthly revenue
average_monthly_revenue = monthly_revenue.mean()

print("\nBusiness Question 3: Monthly Revenue")
print(monthly_revenue)

print("\nAverage Monthly Revenue")
print(average_monthly_revenue)

print("\nMonths Above Average")
print(monthly_revenue[monthly_revenue > average_monthly_revenue])

print("\nMonths Below Average")
print(monthly_revenue[monthly_revenue < average_monthly_revenue])

# Calculate month-to-month percentage changes
monthly_change = monthly_revenue.pct_change() * 100

print("\nMonth-to-Month Revenue Changes (%)")
print(monthly_change)



# Create chart for Section 7
monthly_revenue.plot(
    kind="bar",
    figsize=(12, 6),
    color=[
        "#006747", "#CFC493", "#009374", "#80B0A6",
        "#006747", "#CFC493", "#009374", "#80B0A6",
        "#006747", "#CFC493", "#009374", "#80B0A6"
    ]
)
plt.axhline(
    y=average_monthly_revenue,
    color="#CFC493",
    linestyle=":",
    linewidth=2,
    label="Monthly Average"
)

plt.title("Monthly Revenue in 2025")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(
    ticks=range(12),
    labels=["Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    rotation=0
)
plt.legend()
plt.tight_layout()

plt.savefig("charts/monthly_revenue.png", dpi=300, bbox_inches="tight")
plt.show()


# 8. EXPORT CLEANED DATASET ----------

df.to_csv("data/retail_sales_cleaned.csv", index=False)

print("\nCleaned dataset exported successfully.")