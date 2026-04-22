import pandas as pd

# Load data
df = pd.read_csv("spending.csv")

print("DATA:")
print(df)

# Total spending
total = df["Amount"].sum()
print("\nTotal Spending:", total)

# Category-wise spending
category = df.groupby("Category")["Amount"].sum()
print("\nCategory-wise Spending:")
print(category)

# Highest spending category
top_category = category.idxmax()
print("\nTop Spending Category:", top_category)

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Monthly spending
df["Month"] = df["Date"].dt.month

monthly = df.groupby("Month")["Amount"].sum()
print("\nMonthly Spending:")
print(monthly)