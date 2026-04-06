import pandas as pd

df = pd.read_csv('sales_data.csv')

print("First 5 Rows of Dataset:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape (Rows, Columns):")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nChecking Missing Values:")
print(df.isnull().sum())

print("\nAverage Values:")
print(df.mean(numeric_only=True))

print("\nMaximum Values:")
print(df.max(numeric_only=True))

print("\nMinimum Values:")
print(df.min(numeric_only=True))