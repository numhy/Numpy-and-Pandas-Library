# #Excercise No 1
# import numpy as np

# scores = np.array([
#     [78, 85, 90, 72],
#     [35, 50, 42, 38],
#     [92, 88, 95, 98]
# ])


# student_avg = np.mean(scores, axis=1)


# subject_avg = np.mean(scores, axis=0)

# highest = np.max(scores)

# below_40 = np.sum(scores < 40)


# grace_marks = np.minimum(scores[0] + 5, 100)

# # Display results
# print("Original Marks:")
# print(scores)

# print("\nAverage per student:")
# print(np.round(student_avg, 2))

# print("\nAverage per subject:")
# print(np.round(subject_avg, 2))

# print("\nHighest Marks:", highest)

# print("Marks Below 40:", below_40)

# print("Grace Marks for Student 1:", grace_marks)


# Excercise No 2

import pandas as pd

# 1. Load sales.csv and add a total column
df = pd.read_csv("sales.csv")
df["total"] = df["qty"] * df["price"]

# 2. Total revenue and revenue per city
total_revenue = df["total"].sum()
by_city = df.groupby("city")["total"].sum().sort_values(ascending=False)

top_city = by_city.index[0]
top_city_rev = by_city.iloc[0]

# 3. Best-selling product by quantity
by_product = df.groupby("product")["qty"].sum().sort_values(ascending=False)

best_product = by_product.index[0]
best_product_qty = by_product.iloc[0]

# 4. Revenue per month
df["date"] = pd.to_datetime(df["date"])
df["month_num"] = df["date"].dt.month
df["month"] = df["date"].dt.strftime("%b")

by_month = (
    df.groupby(["month_num", "month"])["total"]
    .sum()
    .reset_index()
    .sort_values("month_num")
)

# Print exact output like Example run
print(f"Total revenue: Rs {total_revenue:,.0f}")
print(f"Top city: {top_city} (Rs {top_city_rev:,.0f})")
print(f"Best product: {best_product} ({best_product_qty:.0f} sold)")
print()
print("Revenue by month:")
for _, row in by_month.iterrows():
    print(f"{row['month']:<5}{row['total']:,.0f}")

# 5. Save per-city summary to sales_summary.xlsx
by_city.reset_index().to_excel("sales_summary.xlsx", index=False)
print("Saved sales_summary.xlsx")
