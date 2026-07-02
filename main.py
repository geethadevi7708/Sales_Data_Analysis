import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv("sales.csv")

# Create Total Sales column
data["Total Sales"] = data["Quantity"] * data["Price"]

# Display complete data
print("SALES DATA")
print(data)

# Total Sales
print("\nTotal Sales:", data["Total Sales"].sum())

# Product-wise Sales
print("\nProduct-wise Sales:")
product_sales = data.groupby("Product")["Total Sales"].sum()
print(product_sales)

# Month-wise Sales
print("\nMonth-wise Sales:")
month_sales = data.groupby("Month")["Total Sales"].sum()
print(month_sales)

# Highest Selling Product
print("\nHighest Selling Product:")
print(product_sales.idxmax())

# Average Sales
print("\nAverage Sales:", data["Total Sales"].mean())

# Bar Chart
product_sales.plot(kind="bar")
plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()