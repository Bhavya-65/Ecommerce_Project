import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# --------------------------------------------------
# STEP 1: Create folders if they do not exist
# --------------------------------------------------
os.makedirs("charts", exist_ok=True)

# --------------------------------------------------
# STEP 2: Load dataset
# --------------------------------------------------
df = pd.read_csv("data/ecommerce.csv", encoding="latin1")

print("Original dataset shape:", df.shape)

# --------------------------------------------------
# STEP 3: Basic cleaning and date conversion
# --------------------------------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

# Drop rows where date conversion failed
df = df.dropna(subset=["Order Date", "Ship Date"])

# Remove duplicates if any
df = df.drop_duplicates()

# --------------------------------------------------
# STEP 4: Create new useful columns
# --------------------------------------------------
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")
df["Quarter"] = df["Order Date"].dt.quarter
df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)
df["QuarterLabel"] = df["Order Date"].dt.to_period("Q").astype(str)

# Save cleaned dataset
df.to_csv("data/ecommerce_cleaned.csv", index=False)
print("Cleaned dataset saved as data/ecommerce_cleaned.csv")

# --------------------------------------------------
# STEP 5: Monthly Sales Trend
# --------------------------------------------------
monthly_sales = df.groupby("YearMonth")["Sales"].sum().sort_index()

plt.figure(figsize=(12, 6))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_sales_trend.png")
plt.show()

# --------------------------------------------------
# STEP 6: Quarterly Sales Trend
# --------------------------------------------------
quarterly_sales = df.groupby("QuarterLabel")["Sales"].sum().sort_index()

plt.figure(figsize=(10, 5))
quarterly_sales.plot(kind="bar")
plt.title("Quarterly Sales Trend")
plt.xlabel("Quarter")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/quarterly_sales_trend.png")
plt.show()

# --------------------------------------------------
# STEP 7: Top 10 Products by Sales
# --------------------------------------------------
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
top_products.plot(kind="bar")
plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.show()

# --------------------------------------------------
# STEP 8: Category-wise Sales
# --------------------------------------------------
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/category_sales.png")
plt.show()

# --------------------------------------------------
# STEP 9: Category-wise Profit
# --------------------------------------------------
category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
category_profit.plot(kind="bar")
plt.title("Category-wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/category_profit.png")
plt.show()

# --------------------------------------------------
# STEP 10: Region-wise Sales
# --------------------------------------------------
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Region-wise Sales Performance")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/region_sales.png")
plt.show()

# --------------------------------------------------
# STEP 11: Region-wise Profit
# --------------------------------------------------
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
region_profit.plot(kind="bar")
plt.title("Region-wise Profit Performance")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/region_profit.png")
plt.show()

# --------------------------------------------------
# STEP 12: Sub-Category Sales
# --------------------------------------------------
subcat_sales = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
subcat_sales.plot(kind="bar")
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/top_subcategories.png")
plt.show()

# --------------------------------------------------
# STEP 13: Profit vs Sales
# --------------------------------------------------
plt.figure(figsize=(8, 6))
plt.scatter(df["Sales"], df["Profit"], alpha=0.5)
plt.title("Profit vs Sales")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("charts/profit_vs_sales.png")
plt.show()

# --------------------------------------------------
# STEP 14: Monthly Sales Trend Line / Forecast View
# --------------------------------------------------
monthly_sales_df = df.groupby("YearMonth")["Sales"].sum().reset_index()
monthly_sales_df["MonthIndex"] = range(len(monthly_sales_df))

x = monthly_sales_df["MonthIndex"]
y = monthly_sales_df["Sales"]

z = np.polyfit(x, y, 1)
p = np.poly1d(z)

plt.figure(figsize=(12, 6))
plt.plot(monthly_sales_df["YearMonth"], y, marker="o", label="Actual Sales")
plt.plot(monthly_sales_df["YearMonth"], p(x), linestyle="--", label="Trend Line")
plt.title("Monthly Sales with Trend Line")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("charts/sales_forecast_trend.png")
plt.show()

# --------------------------------------------------
# STEP 15: Print useful summary for report writing
# --------------------------------------------------
print("\n----- SUMMARY RESULTS -----")

print("\nTop 5 Products by Sales:")
print(df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(5))

print("\nTop Categories by Sales:")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

print("\nRegion-wise Sales:")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

print("\nRegion-wise Profit:")
print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False))

print("\nMost Profitable Categories:")
print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False))

print("\nProject completed successfully. All charts saved in charts folder.")