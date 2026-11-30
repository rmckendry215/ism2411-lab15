
# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Author: Randall McKendry
# Run with: python3 aggregate.py

# start code for lab 15:

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Q1: Revenue by region
# Exercise 1
print("--- Exercise 1 ---")

df = pd.read_csv("data/clean_sales.csv")

region = df.groupby("region")["revenue"].sum().reset_index()
region = region.sort_values("revenue", ascending=False)

print(region)

plt.bar(region["region"], region["revenue"], color="blue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Q2: Monthly revenue trend
# Exercise 2
print("--- Exercise 2 ---")

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print(monthly)

plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

print(monthly["revenue"].mean())
print(monthly["revenue"].max())

# Q3: Order size distribution
# Exercise 3
print("--- Exercise 3 ---")

sns.histplot(df["revenue"], bins=20)
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.close()
# I noticed that the Seaborn chart looks a little different, but it shows the same information.

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

# Q4: Revenue by product category
# Exercise 4
print("--- Exercise 4 ---")

category = df.groupby("product_category")["revenue"].sum().reset_index()
category = category.sort_values("revenue", ascending=False)

print(category)

# I chose a bar chart b/c it makes it easy to compare revenue between the product categories.

plt.bar(category["product_category"], category["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Exercise 5 - Changed Seaborn chart. Followed the instructions on lab assignment. 

# Exercise 6
print("--- Exercise 6 ---")

summary = df.groupby("region")["revenue"].agg(["sum", "count"])

summary["average_order"] = summary["sum"] / summary["count"]

print(summary)

# Exercise 7 - Added the Code Organization sections. 


# Reflection Questions:

# 1. Look at each of your four charts. If someone who had never seen this dataset looked at them for 10 seconds, could they state the key finding? If not, what needs to change?
# I think someone could understand my charts because they all have titles and labels that explain what the data is showing.

# 2. Practice writing a sentence with numbers and context for each of your three required charts.
# The South had the highest revenue at $605,454.95, which was about 28.6% above the regional average. December had the highest monthly revenue at $199,684.11, which was about 26.5% above average. The average order value was $409.32, while the median was only $144.99, showing how larger orders affected the average.

# 3. This lab is the capstone dress rehearsal. What felt difficult or unclear?
# The hardest part for me was learning how to create the different charts because most of the code was new to me. Once I understood what each line did, it became easier.
