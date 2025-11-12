import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = pd.read_csv("sales.csv")


print("First 5 rows:")
print(data.head(), "\n")


total_sales = data["Sales"].sum()
average_sales = data["Sales"].mean()
top_product = data.groupby("Product")["Sales"].sum().idxmax()
sales_by_region = data.groupby("Region")["Sales"].sum()

print(f"Total Sales: {total_sales}")
print(f"Average Sales: {average_sales:.2f}")
print(f"Top Selling Product: {top_product}\n")
print("Sales by Region:")
print(sales_by_region)
print("\n")


plt.figure(figsize=(6,4))
plt.bar(sales_by_region.index, sales_by_region.values, color="skyblue")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


category_sales = data.groupby("Category")["Sales"].sum()
plt.figure(figsize=(6,6))
plt.pie(category_sales.values, labels=category_sales.index, autopct="%1.1f%%", startangle=90)
plt.title("Sales by Category")
plt.show()
