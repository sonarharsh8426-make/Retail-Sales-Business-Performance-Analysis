from itertools import groupby
from logging import fatal

import matplotlib.pyplot as plt 
from ollama import chat
from pyparsing import alphas
import seaborn as sns  
import pandas as pd
from torch import segment_reduce 

charts=pd.read_excel(r"retail_sales_cleaned.xlsx")
print(charts.head())
print(charts.shape)

# category_wise sales and profit 

category_wise=charts.groupby("Category").agg({

    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()
print(category_wise)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Sales Bar Plot
sns.barplot(data=category_wise, x="Category", y="Sales_INR", ax=axes[0])
axes[0].set_title("Category-wise Sales")
axes[0].set_xlabel("Category")
axes[0].set_ylabel("Total Sales (INR)")
axes[0].grid(axis="y", alpha=0.3)

# Profit Bar Plot
sns.barplot(data=category_wise, x="Category", y="Profit_INR", ax=axes[1])
axes[1].set_title("Category-wise Profit")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Total Profit (INR)")
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

#region-wise 
region=charts.groupby("Region").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()
print(region)
#chart region-sales 
fig,axes=plt.subplots(1, 2, figsize=(14, 5))

sns.barplot(data=region.reset_index(),x="Region",y="Sales_INR",ax=axes[0])
axes[0].set_title("Region-wise sales")
axes[0].set_xlabel("Region")
axes[0].set_ylabel("total sales(INR)")
axes[0].grid(axis="y",alpha=0.3)

# for profit
sns.barplot(data=region.reset_index(),x="Region",y="Profit_INR",ax=axes[1])
axes[1].set_title("Region-wise profit")
axes[1].set_xlabel("Region")
axes[1].set_ylabel("total Profit(INR)")
axes[1].grid(axis="y",alpha=0.3)

plt.tight_layout()
plt.show()

#customer_segment
segment=charts.groupby("Customer_Segment").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()
print(segment)

# charts segment
fig,axes=plt.subplots(1,2,figsize=(14,5))
sns.barplot(data=segment,x="Customer_Segment",y="Sales_INR",ax=axes[0])
axes[0].set_title("segment sales")
axes[0].set_xlabel("segment")
axes[0].set_ylabel("total sales(INR)")
axes[0].grid(axis="y",alpha=0.3)

sns.barplot(data=segment,x="Customer_Segment",y="Profit_INR",ax=axes[1])
axes[1].set_title("segment profit")
axes[1].set_xlabel("segment")
axes[1].set_ylabel("total sales(INR)")
axes[1].grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.show()

# payment mode and charts  

payment=charts.groupby("Payment_Mode").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})
print(payment)

fig,axes=plt.subplots(1,2,figsize=(14,5))
sns.barplot(data=payment,x="Payment_Mode",y="Sales_INR",ax=axes[1])
axes[1].set_title("paymet_mode_analysis")
axes[1].set_xlabel("payment_model")
axes[1].set_ylabel("total sales(INR)")
axes[1].grid(axis="y",alpha=0.3)

sns.barplot(data=payment,x="Payment_Mode",y="Profit_INR",ax=axes[0])
axes[0].set_title("paymet_mode_analysis")
axes[0].set_xlabel("payment_model")
axes[0].set_ylabel("total profit(INR)")
axes[0].grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.show()

#order-status wise profit and sales 
order=charts.groupby("Order_Status").agg({

    "Profit_INR":"sum",
    "Sales_INR": "sum",

})
fig,axes=plt.subplots(1,2,figsize=(14,5))
sns.barplot(data=order,x="Order_Status",y="Profit_INR",ax=axes[0])
axes[0].set_title("Order Status-wise profit")
axes[0].grid(axis="y",alpha=0.3)

sns.barplot(data=order,x="Order_Status",y="Sales_INR",ax=axes[1])
axes[1].set_title("Order Status-wise Sales")
axes[1].grid(axis="y",alpha=0.3)
plt.tight_layout()
plt.show()

#monthly profit and sales 
# Monthly Sales and Profit Analysis

charts["Order_Date"] = pd.to_datetime(charts["Order_Date"])

monthly_wise = charts.groupby(
    charts["Order_Date"].dt.to_period("M")
).agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()

monthly_wise["Order_Date"] = monthly_wise["Order_Date"].dt.to_timestamp()

print(monthly_wise.head())

# Monthly Sales and Profit Line Plot

fig, axes = plt.subplots(2, 1, figsize=(14, 8))

# Monthly Sales
sns.lineplot(data=monthly_wise, x="Order_Date", y="Sales_INR", ax=axes[0])
axes[0].set_title("Monthly Sales Trend")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Total Sales (INR)")
axes[0].grid(alpha=0.3)

# Monthly Profit
sns.lineplot(data=monthly_wise, x="Order_Date", y="Profit_INR", ax=axes[1])
axes[1].set_title("Monthly Profit Trend")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Total Profit (INR)")
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.show()

# Monthly Sales vs Profit Combined Plot

fig, ax1 = plt.subplots(figsize=(14, 6))

# Sales Line
sns.lineplot(
    data=monthly_wise,
    x="Order_Date",
    y="Sales_INR",
    ax=ax1,
    color="blue",
    label="Sales"
)

ax1.set_xlabel("Month")
ax1.set_ylabel("Sales (INR)", color="blue")
ax1.tick_params(axis="y", labelcolor="blue")

# Profit Line - Second Y Axis
ax2 = ax1.twinx()

sns.lineplot(
    data=monthly_wise,
    x="Order_Date",
    y="Profit_INR",
    ax=ax2,
    color="red",
    label="Profit"
)

ax2.set_ylabel("Profit (INR)", color="red")
ax2.tick_params(axis="y", labelcolor="red")

plt.title("Monthly Sales vs Profit Trend")
ax1.grid(alpha=0.3)

plt.tight_layout()
plt.show()

charts["Year"]=charts["Order_Date"].dt.year

year_wise=charts.groupby("Year").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()
print(year_wise)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Year-wise Sales
sns.barplot(data=year_wise, x="Year", y="Sales_INR", ax=axes[0])
axes[0].set_title("Year-wise Sales")
axes[0].set_xlabel("Year")
axes[0].set_ylabel("Total Sales (INR)")
axes[0].grid(axis="y", alpha=0.3)

# Year-wise Profit
sns.barplot(data=year_wise, x="Year", y="Profit_INR", ax=axes[1])
axes[1].set_title("Year-wise Profit")
axes[1].set_xlabel("Year")
axes[1].set_ylabel("Total Profit (INR)")
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

# Quarter-wise Sales and Profit

charts["Quarter"] = charts["Order_Date"].dt.to_period("Q")

quarter_wise = charts.groupby("Quarter").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()

quarter_wise["Quarter"] = quarter_wise["Quarter"].astype(str)

print(quarter_wise)

fig, axes = plt.subplots(2, 1, figsize=(15, 9))

# Quarter-wise Sales
sns.barplot(data=quarter_wise, x="Quarter", y="Sales_INR", ax=axes[0])
axes[0].set_title("Quarter-wise Sales")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(axis="y", alpha=0.3)

# Quarter-wise Profit
sns.barplot(data=quarter_wise, x="Quarter", y="Profit_INR", ax=axes[1])
axes[1].set_title("Quarter-wise Profit")
axes[1].tick_params(axis="x", rotation=45)
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

# Day-wise Sales and Profit
charts["day"] = charts["Order_Date"].dt.day_name()

day_wise = charts.groupby("day").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()

# Correct Day Order
day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

day_wise["day"] = pd.Categorical(
    day_wise["day"],
    categories=day_order,
    ordered=True
)

day_wise = day_wise.sort_values("day")

print(day_wise["day"].tolist())
# Day-wise Sales and Profit

fig, axes = plt.subplots(2, 1, figsize=(14, 8))

# Sales
sns.lineplot(data=day_wise, x="day", y="Sales_INR", marker="o", ax=axes[0])
axes[0].set_title("Day-wise Sales")
axes[0].grid(alpha=0.3)

# Profit
sns.lineplot(data=day_wise, x="day", y="Profit_INR", marker="o", ax=axes[1])
axes[1].set_title("Day-wise Profit")
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.show()

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sns.barplot(data=day_wise, x="day", y="Sales_INR", ax=axes[0])
axes[0].set_title("Day-wise Sales Comparison")
axes[0].grid(axis="y", alpha=0.3)

sns.barplot(data=day_wise, x="day", y="Profit_INR", ax=axes[1])
axes[1].set_title("Day-wise Profit Comparison")
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

# product-wise top do sales 
product_wise = charts.groupby("Product_Name").agg({
    "Profit_INR": "sum",
    "Sales_INR": "sum"
})

top_10_products = product_wise.sort_values(
    by="Sales_INR",
    ascending=False
).head(10)

print(top_10_products)
print("Total Products:", len(top_10_products))

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_products,
    x="Product_Name",
    y="Sales_INR"
)

plt.title("Top 10 Products by Sales")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

#profit 
top_10_profit = product_wise.sort_values(
    by="Profit_INR",
    ascending=False
).head(10).reset_index()

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_profit,
    x="Product_Name",
    y="Profit_INR"
)

plt.title("Top 10 Products by Profit")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

#customer wise analysis

customer=charts.groupby(["Customer_ID","Customer_Name"]).agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

print(customer.sort_values(by="Sales_INR",ascending=False).head(10))

top_10_customer=customer.sort_values(by="Sales_INR")

top_10_customer = customer.sort_values(
    by="Sales_INR",
    ascending=False
).head(10).reset_index()

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_customer,
    x="Customer_Name",
    y="Sales_INR"
)

plt.title("Top 10 Customers by Sales")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

#profit 
plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_customer,
    x="Customer_Name",
    y="Profit_INR"
)

plt.title("Top 10 Customers by profit")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

#discount
discount=charts.groupby("Discount").agg({

    "Sales_INR": "sum",
    "Profit_INR": "sum"
}).reset_index()
print(discount.round(2))

# chart-bar  
fig,axes=plt.subplots(1,2,figsize=(14,5))
sns.barplot(data=discount,x="Discount",y="Sales_INR",ax=axes[0])

axes[0].set_title("Discount-wise Sales")
axes[0].grid(axis="y", alpha=0.3)

sns.barplot(
    data=discount,
    x="Discount",
    y="Profit_INR",
    ax=axes[1]
)
axes[1].set_title("Discount-wise Profit")
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

#final Overall Business KPIs
overall_summary = {
    "Total Sales": charts["Sales_INR"].sum(),
    "Total Profit": charts["Profit_INR"].sum(),
    "Total Orders": charts["Order_ID"].nunique(),
    "Total Customers": charts["Customer_ID"].nunique(),
    "Profit Margin": (
        charts["Profit_INR"].sum() /
        charts["Sales_INR"].sum()
    ) * 100
}

summary_df = pd.DataFrame(
    overall_summary.items(),
    columns=["KPI", "Value"]
)

summary_df["Value"] = summary_df["Value"].round(2)

print(summary_df.to_string(index=False))

#Category-wise Business Insights
category_insights = charts.groupby("Category").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

category_insights["Profit_Margin"] = (
    category_insights["Profit_INR"] /
    category_insights["Sales_INR"]
) * 100

print(category_insights.round(2))

#Region-wise Business Insights

region_insights = charts.groupby("Region").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

region_insights["Profit_Margin"] = (
    region_insights["Profit_INR"] /
    region_insights["Sales_INR"]
) * 100

print(region_insights.round(2))


# 1. Customer Segment Analysis
segment_insights = charts.groupby("Customer_Segment").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

segment_insights["Profit_Margin"] = (
    segment_insights["Profit_INR"] /
    segment_insights["Sales_INR"]
) * 100

print("\nCUSTOMER SEGMENT ANALYSIS")
print(segment_insights.round(2))


# 2. Payment Mode Analysis
payment_insights = charts.groupby("Payment_Mode").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Order_ID": "nunique"
})

payment_insights.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

payment_insights["Profit_Margin"] = (
    payment_insights["Profit_INR"] /
    payment_insights["Sales_INR"]
) * 100

print("\nPAYMENT MODE ANALYSIS")
print(payment_insights.round(2))


# 3. Order Status Analysis
status_insights = charts.groupby("Order_Status").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Order_ID": "nunique"
})

status_insights.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

status_insights["Profit_Margin"] = (
    status_insights["Profit_INR"] /
    status_insights["Sales_INR"]
) * 100

print("\nORDER STATUS ANALYSIS")
print(status_insights.round(2))


# 4. Shipping Mode Analysis
shipping_insights = charts.groupby("Ship_Mode").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Shipping_Cost_INR": "sum",
    "Order_ID": "nunique"
})

shipping_insights.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

shipping_insights["Profit_Margin"] = (
    shipping_insights["Profit_INR"] /
    shipping_insights["Sales_INR"]
) * 100

print("\nSHIPPING MODE ANALYSIS")
print(shipping_insights.round(2))


# 5. Sub-Category Analysis
subcategory_insights = charts.groupby("Sub_Category").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

subcategory_insights["Profit_Margin"] = (
    subcategory_insights["Profit_INR"] /
    subcategory_insights["Sales_INR"]
) * 100

print("\nSUB-CATEGORY ANALYSIS")
print(subcategory_insights.sort_values(
    by="Sales_INR", ascending=False
).round(2))


# 6. State-wise Analysis
state_insights = charts.groupby("State").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

state_insights["Profit_Margin"] = (
    state_insights["Profit_INR"] /
    state_insights["Sales_INR"]
) * 100

print("\nSTATE-WISE ANALYSIS")
print(state_insights.sort_values(
    by="Sales_INR", ascending=False
).round(2))


# 7. Quantity Analysis
quantity_insights = charts.groupby("Quantity").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Order_ID": "nunique"
})

quantity_insights.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

print("\nQUANTITY ANALYSIS")
print(quantity_insights.round(2))


# 8. Year-wise Analysis
charts["Year"] = charts["Order_Date"].dt.year

year_insights = charts.groupby("Year").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

year_insights["Profit_Margin"] = (
    year_insights["Profit_INR"] /
    year_insights["Sales_INR"]
) * 100

print("\nYEAR-WISE ANALYSIS")
print(year_insights.round(2))


#Excel Report Export

with pd.ExcelWriter(
    "Retail_Sales_Final_Analysis.xlsx",
    engine="openpyxl"
) as writer:

    # Overall KPIs
    summary_df.to_excel(
        writer, sheet_name="Overall_KPIs", index=False
    )

    # Business Insights
    category_insights.to_excel(writer, sheet_name="Category")
    region_insights.to_excel(writer, sheet_name="Region")
    segment_insights.to_excel(writer, sheet_name="Customer_Segment")
    payment_insights.to_excel(writer, sheet_name="Payment_Mode")
    status_insights.to_excel(writer, sheet_name="Order_Status")
    shipping_insights.to_excel(writer, sheet_name="Shipping")
    subcategory_insights.to_excel(writer, sheet_name="Sub_Category")
    state_insights.to_excel(writer, sheet_name="State")
    quantity_insights.to_excel(writer, sheet_name="Quantity")
    year_insights.to_excel(writer, sheet_name="Year")

    # Product, Customer and Discount
    product_wise.to_excel(writer, sheet_name="Product_Analysis")
    customer.to_excel(writer, sheet_name="Customer_Analysis")
    discount.to_excel(writer, sheet_name="Discount_Analysis")

print("Final Excel Report Created Successfully!")
