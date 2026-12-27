
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("SampleSuperstore.csv")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())


# ==========================================
# 2. BASIC DATA ANALYSIS
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())


# ==========================================
# 3. DATA CLEANING
# ==========================================

df_cleaned = df.drop_duplicates()
# Statistical check: relationship between discount and profit

correlation = df_cleaned["Discount"].corr(df_cleaned["Profit"])

print("\n========== STATISTICAL CHECK ==========")
print("Correlation between Discount and Profit:", round(correlation, 3))

if correlation < 0:
    print("There is a negative relationship between discount and profit.")
elif correlation > 0:
    print("There is a positive relationship between discount and profit.")
else:
    print("There is no linear relationship between discount and profit.")

print("\nOriginal Dataset Shape:", df.shape)
print("Cleaned Dataset Shape:", df_cleaned.shape)
print("Remaining Duplicates:", df_cleaned.duplicated().sum())


# ==========================================
# 4. CATEGORY-WISE ANALYSIS
# ==========================================

category_analysis = df_cleaned.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print("\nCategory-wise Analysis:")
print(category_analysis.round(2))

# Category Sales Chart

plt.figure(figsize=(8, 5))

category_analysis["Total_Sales"].plot(
    kind="bar",
    title="Sales by Category"
)

plt.xlabel("Category")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()


# Category Profit Chart

plt.figure(figsize=(8, 5))

category_analysis["Total_Profit"].plot(
    kind="bar",
    title="Profit by Category"
)

plt.xlabel("Category")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("category_profit.png")
plt.close()


# ==========================================
# 5. SUB-CATEGORY ANALYSIS
# ==========================================

subcategory_analysis = df_cleaned.groupby("Sub-Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values("Total_Profit")

print("\nSub-Category Analysis:")
print(subcategory_analysis.round(2))

print("\nMost Profitable Sub-Category:")
print(subcategory_analysis["Total_Profit"].idxmax())

print("\nLeast Profitable Sub-Category:")
print(subcategory_analysis["Total_Profit"].idxmin())


plt.figure(figsize=(10, 7))

subcategory_analysis["Total_Profit"].plot(
    kind="barh",
    title="Profit by Sub-Category"
)

plt.xlabel("Total Profit ($)")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.savefig("subcategory_profit.png")
plt.close()


# ==========================================
# 6. DISCOUNT ANALYSIS
# ==========================================

discount_analysis = df_cleaned.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print("\nDiscount-wise Analysis:")
print(discount_analysis.round(2))


plt.figure(figsize=(9, 5))

discount_analysis["Total_Profit"].plot(
    marker="o",
    title="Discount vs Profit"
)

plt.xlabel("Discount")
plt.ylabel("Total Profit ($)")
plt.grid(True)
plt.tight_layout()
plt.savefig("discount_profit.png")
plt.close()


# ==========================================
# 7. REGION-WISE ANALYSIS
# ==========================================

region_analysis = df_cleaned.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print("\nRegion-wise Analysis:")
print(region_analysis.round(2))


plt.figure(figsize=(8, 5))

region_analysis["Total_Sales"].plot(
    kind="bar",
    title="Sales by Region"
)

plt.xlabel("Region")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("region_sales.png")
plt.close()


plt.figure(figsize=(8, 5))

region_analysis["Total_Profit"].plot(
    kind="bar",
    title="Profit by Region"
)

plt.xlabel("Region")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("region_profit.png")
plt.close()


# ==========================================
# 8. CUSTOMER SEGMENT ANALYSIS
# ==========================================

segment_analysis = df_cleaned.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print("\nCustomer Segment Analysis:")
print(segment_analysis.round(2))


plt.figure(figsize=(8, 5))

segment_analysis["Total_Sales"].plot(
    kind="bar",
    title="Sales by Customer Segment"
)

plt.xlabel("Customer Segment")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("segment_sales.png")
plt.close()


plt.figure(figsize=(8, 5))

segment_analysis["Total_Profit"].plot(
    kind="bar",
    title="Profit by Customer Segment"
)

plt.xlabel("Customer Segment")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("segment_profit.png")
plt.close()


# ==========================================
# 9. SHIPPING MODE ANALYSIS
# ==========================================

shipping_analysis = df_cleaned.groupby("Ship Mode").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print("\nShipping Mode Analysis:")
print(shipping_analysis.round(2))


plt.figure(figsize=(8, 5))

shipping_analysis["Total_Sales"].plot(
    kind="bar",
    title="Sales by Shipping Mode"
)

plt.xlabel("Shipping Mode")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("shipping_sales.png")
plt.close()


plt.figure(figsize=(8, 5))

shipping_analysis["Total_Profit"].plot(
    kind="bar",
    title="Profit by Shipping Mode"
)

plt.xlabel("Shipping Mode")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("shipping_profit.png")
plt.close()


# ==========================================
# 10. STATE-WISE ANALYSIS
# ==========================================

state_analysis = df_cleaned.groupby("State").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

top_states_sales = state_analysis.sort_values(
    "Total_Sales", ascending=False
).head(10)

top_states_profit = state_analysis.sort_values(
    "Total_Profit", ascending=False
).head(10)

bottom_states_profit = state_analysis.sort_values(
    "Total_Profit"
).head(10)

print("\nTop 10 States by Sales:")
print(top_states_sales.round(2))

print("\nTop 10 States by Profit:")
print(top_states_profit.round(2))

print("\nBottom 10 States by Profit:")
print(bottom_states_profit.round(2))


plt.figure(figsize=(10, 6))

top_states_sales["Total_Sales"].sort_values().plot(
    kind="barh",
    title="Top 10 States by Sales"
)

plt.xlabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("top_states_sales.png")
plt.close()


plt.figure(figsize=(10, 6))

bottom_states_profit["Total_Profit"].plot(
    kind="barh",
    title="Bottom 10 States by Profit"
)

plt.xlabel("Total Profit ($)")
plt.tight_layout()
plt.savefig("bottom_states_profit.png")
plt.close()


# ==========================================
# 11. SAVE CLEANED DATA AND TABLES
# ==========================================

os.makedirs("Analysis_Reports", exist_ok=True)

df_cleaned.to_csv("cleaned_superstore.csv", index=False)

category_analysis.to_csv("Analysis_Reports/category_analysis.csv")
subcategory_analysis.to_csv("Analysis_Reports/subcategory_analysis.csv")
discount_analysis.to_csv("Analysis_Reports/discount_analysis.csv")
region_analysis.to_csv("Analysis_Reports/region_analysis.csv")
segment_analysis.to_csv("Analysis_Reports/segment_analysis.csv")
shipping_analysis.to_csv("Analysis_Reports/shipping_analysis.csv")
state_analysis.to_csv("Analysis_Reports/state_analysis.csv")

print("\nAll Analysis Tables Saved Successfully!")


# ==========================================
# 12. SIMPLE DASHBOARD
# ==========================================

total_sales = df_cleaned["Sales"].sum()
total_profit = df_cleaned["Profit"].sum()
total_quantity = df_cleaned["Quantity"].sum()
total_records = len(df_cleaned)

profit_margin = (total_profit / total_sales) * 100

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

fig.suptitle("SUPERSTORE SALES DASHBOARD", fontsize=18)

# Sales by Category

category_analysis["Total_Sales"].plot(
    kind="bar",
    ax=axes[0, 0],
    title="Sales by Category"
)

axes[0, 0].set_ylabel("Sales ($)")
axes[0, 0].tick_params(axis="x", rotation=0)

# Profit by Region

region_analysis["Total_Profit"].plot(
    kind="bar",
    ax=axes[0, 1],
    title="Profit by Region"
)

axes[0, 1].set_ylabel("Profit ($)")
axes[0, 1].tick_params(axis="x", rotation=0)

# Top 5 States by Profit

state_analysis["Total_Profit"].sort_values(
    ascending=False
).head(5).sort_values().plot(
    kind="barh",
    ax=axes[1, 0],
    title="Top 5 States by Profit"
)

axes[1, 0].set_xlabel("Profit ($)")

# Key Business Figures

axes[1, 1].axis("off")

dashboard_text = (
    f"Total Sales: ${total_sales:,.2f}\n\n"
    f"Total Profit: ${total_profit:,.2f}\n\n"
    f"Total Quantity: {total_quantity:,}\n\n"
    f"Total Records: {total_records:,}\n\n"
    f"Profit Margin: {profit_margin:.2f}%"
)

axes[1, 1].text(
    0.1, 0.5,
    dashboard_text,
    fontsize=15,
    verticalalignment="center"
)

plt.tight_layout()
plt.savefig(os.path.abspath("superstore_dashboard.png"), dpi=300)
plt.close()


# ==========================================
# 13. FINAL BUSINESS OBSERVATIONS
# ==========================================

print("\n========== BUSINESS OBSERVATIONS ==========")

print(
    "1. Technology is the highest sales and profit category."
)

print(
    "2. Copiers is the most profitable sub-category."
)

print(
    "3. Tables is the least profitable sub-category."
)

print(
    "4. West region has the highest sales and profit."
)

print(
    "5. Consumer segment contributes the highest sales."
)

print(
    "6. Standard Class has the highest sales among shipping modes."
)

print(
    "7. California has the highest state-wise profit."
)

print(
    "8. Texas has the lowest state-wise profit."
)

print(
    "9. Higher discount levels are associated with negative "
    "total profit in several discount groups."
)

print("\n==========================================")
print("PROJECT ANALYSIS COMPLETED SUCCESSFULLY!")
print("==========================================")
print("\nDashboard saved as superstore_dashboard.png")
print("Cleaned dataset and analysis tables saved.")
