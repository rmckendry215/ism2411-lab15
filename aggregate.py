
# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Author: Randall McKendry
# Run with: python3 aggregate.py

# start code for lab 15:

import pandas as pd
import matplotlib.pyplot as plt

# Q1: Revenue by region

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
