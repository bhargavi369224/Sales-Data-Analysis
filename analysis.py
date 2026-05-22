import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.csv")

# Display data
print("Sales Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Statistical summary
print("\nStatistics:")
print(df.describe())

# Total sales and profit
print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

# Correlation
print("\nCorrelation:")
print(df[["Sales", "Profit", "Quantity"]].corr())

# Sales by product chart
sales_by_product = df.groupby("Product")["Sales"].sum()

sales_by_product.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()