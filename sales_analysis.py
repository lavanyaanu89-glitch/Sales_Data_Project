import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("superstore.csv/train.csv")

# -------------------------------
# 1. Sales by Category
# -------------------------------
category_sales = data.groupby("Category")["Sales"].sum()

plt.figure(figsize=(10,6))
category_sales.plot(kind="bar")

plt.title("Sales by Category", fontsize=16)
plt.xlabel("Category")
plt.ylabel("Total Sales")

# Make x-axis names straight
plt.xticks(rotation=0)
plt.tight_layout()  # ensures labels do not cut off

plt.savefig("graph_category_sales.png", dpi=300)
plt.show()


# -------------------------------
# 2. Sales by Region
# -------------------------------
region_sales = data.groupby("Region")["Sales"].sum()

plt.figure(figsize=(10,6))
region_sales.plot(kind="bar")

plt.title("Sales by Region", fontsize=16)
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("graph_region_sales.png", dpi=300)
plt.show()


# -------------------------------
# 3. Top 10 Products
# -------------------------------
top_products = data.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))
top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales", fontsize=16)
plt.xlabel("Product Name")
plt.ylabel("Total Sales")

# Straight x-axis names with layout fix
plt.xticks(rotation=30, ha="right")
plt.tight_layout()  # important for long names

plt.savefig("graph_top_products.png", dpi=300)
plt.show()