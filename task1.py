# ===============================
# TASK 1: BIG DATA ANALYSIS
# ===============================

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (FINAL FIXED PATH + ENCODING)
df = pd.read_csv(r"C:\Users\haris\Downloads\archive\Sample - Superstore.csv", encoding='latin1')

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset info
print("\nDataset Info:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Drop missing values
df = df.dropna()

# Basic statistics
print("\nStatistical Summary:")
print(df.describe())

# ===============================
# DATA ANALYSIS
# ===============================

# Total sales by region
sales_region = df.groupby("Region")["Sales"].sum()
print("\nSales by Region:")
print(sales_region)

# Total profit by category
profit_category = df.groupby("Category")["Profit"].sum()
print("\nProfit by Category:")
print(profit_category)

# Top 5 products by sales
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head()
print("\nTop 5 Products:")
print(top_products)

# ===============================
# VISUALIZATION
# ===============================

# Sales by region (bar chart)
plt.figure(figsize=(8,5))
sales_region.plot(kind='bar', title="Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()

# Profit by category (pie chart)
plt.figure(figsize=(6,6))
profit_category.plot(kind='pie', autopct='%1.1f%%', title="Profit by Category")
plt.ylabel("")
plt.show()

# ===============================
# INSIGHTS
# ===============================

print("\nINSIGHTS:")
print("1. Region with highest sales identified.")
print("2. Category contributing highest profit analyzed.")
print("3. Top-performing products identified.")