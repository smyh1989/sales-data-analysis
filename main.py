import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ----------------------------
# File paths
# ----------------------------
base_path = Path(__file__).resolve().parent
file_path = base_path / "sales.csv"

# ----------------------------
# Load data
# ----------------------------
df = pd.read_csv(file_path)

# Clean column names
df.columns = df.columns.str.strip()

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# ----------------------------
# Basic overview
# ----------------------------
print("Columns:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset info:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# ----------------------------
# Analysis 1: Sales by Product Line
# ----------------------------
product_sales = df.groupby("Product line")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
product_sales.plot(kind="bar", title="Sales by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(base_path / "sales_by_product.png")
plt.close()

# ----------------------------
# Analysis 2: Sales by City
# ----------------------------
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
city_sales.plot(kind="bar", title="Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(base_path / "sales_by_city.png")
plt.close()

# ----------------------------
# Analysis 3: Sales by Payment Method
# ----------------------------
payment_sales = df.groupby("Payment")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
payment_sales.plot(kind="bar", title="Sales by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(base_path / "sales_by_payment.png")
plt.close()

# ----------------------------
# Analysis 4: Sales Trend Over Time
# ----------------------------
daily_sales = df.groupby("Date")["Sales"].sum()

plt.figure(figsize=(12, 6))
daily_sales.plot(kind="line", title="Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(base_path / "sales_trend.png")
plt.close()

# ----------------------------
# Key findings
# ----------------------------
top_product = product_sales.idxmax()
top_product_value = product_sales.max()

top_city = city_sales.idxmax()
top_city_value = city_sales.max()

top_payment = payment_sales.idxmax()
top_payment_value = payment_sales.max()

print("\n--- Key Findings ---")
print(f"Top product line: {top_product} ({top_product_value:.2f})")
print(f"Top city: {top_city} ({top_city_value:.2f})")
print(f"Top payment method: {top_payment} ({top_payment_value:.2f})")

# ----------------------------
# Save summary report
# ----------------------------
report_text = f"""
Supermarket Sales Analysis Report
=================================

Objective
---------
Analyze supermarket sales data to identify top-performing product categories, cities, payment methods, and sales trends.

Tools Used
----------
- Python
- Pandas
- Matplotlib

Data Cleaning
-------------
- Loaded CSV dataset
- Stripped extra spaces from column names
- Converted Date column to datetime format
- Checked for missing values

Analysis Performed
------------------
1. Sales by Product Line
2. Sales by City
3. Sales by Payment Method
4. Daily Sales Trend

Key Findings
------------
- Top product line: {top_product} ({top_product_value:.2f})
- Top city: {top_city} ({top_city_value:.2f})
- Top payment method: {top_payment} ({top_payment_value:.2f})

Recommendations
---------------
- Focus promotions on the best-performing product line
- Investigate why lower-performing categories generate less revenue
- Support the most-used payment methods for better customer experience
- Review daily sales trends for future planning
"""

report_path = base_path / "report.txt"
with open(report_path, "w", encoding="utf-8") as f:
    f.write(report_text)

print("\nFiles created successfully:")
print("- sales_by_product.png")
print("- sales_by_city.png")
print("- sales_by_payment.png")
print("- sales_trend.png")
print("- report.txt")