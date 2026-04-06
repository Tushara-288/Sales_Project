import pandas as pd

df = pd.read_csv('sales_data.csv')

print("First 5 rows of dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

df['Quantity'] = df['Quantity'].fillna(0)

df = df.drop_duplicates()

total_revenue = df['Total_Sales'].sum()

best_product = df.groupby('Product')['Quantity'].sum().idxmax()

sales_by_region = df.groupby('Region')['Total_Sales'].sum()

average_sales = df['Total_Sales'].mean()

sales_by_product = df.groupby('Product')['Total_Sales'].sum()

print("\n========== SALES REPORT ==========")

print(f"\nTotal Revenue: ₹{total_revenue:,.2f}")

print(f"\nBest Selling Product: {best_product}")

print(f"\nAverage Sale Value: ₹{average_sales:,.2f}")

print("\nSales by Region:")
print(sales_by_region)

print("\nSales by Product:")
print(sales_by_product)

print("\nTop 5 Sales Transactions:")
print(df.sort_values(by='Total_Sales', ascending=False).head())

print("\n==================================")

import matplotlib.pyplot as plt

sales_by_product = df.groupby('Product')['Total_Sales'].sum()

plt.figure()
sales_by_product.plot(kind='bar')

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.savefig("sales_by_product.png")

plt.show()