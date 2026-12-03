# aggregate.py
# Author: Sophia Nofsinger
# Module 15 Lab: Aggregate & Chart - Capstone Warm-up

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("unit4/ism2411-lab15/data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
print(df.head())

# ==========================================
# Exercise 1: Revenue by region
# ==========================================

print("--- Exercise 1 ---")
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values(by="revenue", ascending=False)
print("\nRevenue by Region:")
print(region_revenue)
plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="#006747")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("unit4/ism2411-lab15/charts/revenue_by_region.png")
plt.show()
average_revenue = region_revenue["revenue"].mean()
print(f"Average revenue per region: ${average_revenue:,.2f}")
highest_revenue = region_revenue["revenue"].max()
percent_above_average = ((highest_revenue - average_revenue) / average_revenue) * 100
print(f"Percentage above average: {percent_above_average:.2f}%")
# The region with the highest revenue is South, at $605,455.

# ==========================================
# Exercise 2: Monthly revenue trend
# ==========================================

print("--- Exercise 2 ---")
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()
print("\nMonthly Revenue:")
print(monthly_revenue)
plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o", color="#CFC493")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("unit4/ism2411-lab15/charts/monthly_trend.png")
plt.show()
average_revenue = monthly_revenue["revenue"].mean()
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
percentage_above_average = ((peak_month["revenue"] - average_revenue) / average_revenue) * 100
print(f"\nPeak Month: {int(peak_month['month'])}), " f"with ${peak_month['revenue']:,.2f} in revenue.")
print(f"Percentage above average: {percentage_above_average:.2f}%")
# The peak month was December which was 26.48% above the average.

# ==========================================
# Exercise 3: Order size distribution
# ==========================================

print("--- Exercise 3 ---")
mean_revenue = df["revenue"].mean()
median_revenue = df["revenue"].median()
print("\nOrder Size Distribution:")
print(f"Mean order revenue: ${mean_revenue:.2f}")
print(f"Median order revenue: ${median_revenue:.2f}")
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#006747", edgecolor="black")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("unit4/ism2411-lab15/charts/q3_order_distribution.png")
plt.show()
# The distribution is right-skewed. A business analyst should use the median not the mean because the mean will be more affected
# by the outliers.

# ==========================================
# Exercise 4: Your own business question
# ==========================================

# Business question: Which product categories have the highest average order value?
# I chose this because I think it would be interesting in regards to Accounting. 
# It helps to identify which categories generate more revenue.
print("--- Exercise 4 ---")
category_average = df.groupby("product_category")["revenue"].mean().reset_index()
category_average = category_average.sort_values(by="revenue", ascending=False)
print("\nAverage Order Value by Product Category:")
print(category_average)
plt.figure(figsize=(10, 6))
plt.bar(category_average["product_category"], category_average["revenue"], color="#814183")
plt.title("Average Order Value by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Order Value ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("unit4/ism2411-lab15/charts/q4_avg_order_value.png")
plt.show()
# The product category with the highest average order value is Electronics.

# ==========================================
# Exercise 5: Seaborn version
# ==========================================

print("--- Exercise 5 ---")
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="region", y="revenue", estimator="sum", errorbar=None, color= "#CFC493")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("unit4/ism2411-lab15/charts/q1_revenue_by_region.png")
plt.show()
# Difference: Seaborn seems much more simple.

# ==========================================
# Exercise 6: Multiple aggregations
# ==========================================

print("--- Exercise 6 ---")
region_stats = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
region_stats.columns = ["region", "total_revenue", "order_count"]
print("\nRevenue and Order Count by Region:")
print(region_stats)
region_stats["average_order_value"] = (region_stats["total_revenue"] / region_stats["order_count"])
most_orders = region_stats.loc[region_stats["order_count"].idxmax()]
highest_average = region_stats.loc[region_stats["average_order_value"].idxmax()]
print(f"\nMost orders: {most_orders['region']}")
print(f"Highest average order value: {highest_average['region']}")
# The region with the most orders is South, with 1465 orders.
# The region with the highest average order value is North.

# ==========================================
# Exercise 7: Notebook tidy-up
# ==========================================

# ==========================================
# SELF-ASSESSMENT / REFLECTION
# ==========================================

# 1. If someone who had never seen this dataset looked at them for 10 seconds, could they state the key finding?
# If not, what needs to change — the chart type, the labels, or the title?
# Answer: Yes. The titles and labels clearly explain what each chart is comparing, the bar charts make it easy to compare
# categories, and the line charts make it easy to see how revenue changes over time.

# 2. The capstone requires you to state your findings as numbers with context:
# "Region X drove $Y in revenue, which is Z% above the average."
# Practice writing that sentence for each of your three required charts.
# Q1: Region South generated the most revenue, bringing in $600,000. This was 29% above the average.
# Q2: December had the highest monthly revenue at $119,648. This was 26% above the average.
# Q3: The average order revenue was $409.32, while the median was $144.99. The distribution was right-skewed, meaning a few
# large orders increased the average.

# 3. What felt difficult or unclear?
# Answer: I think that the most difficult part was figuring out a business question for exercise 4. I had to think about what
# would be relevant to accounting and what would be interesting for me to analyze. I feel much more confident with it now.