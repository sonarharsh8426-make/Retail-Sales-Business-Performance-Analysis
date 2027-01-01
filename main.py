
from altair import Axis
from numpy import outer, positive
import pandas as pd
from pyparsing import alphas

df=pd.read_excel(r"Retail_Sales_Analysis_Dataset.xlsx")

print(df.isnull().sum())

missing_percentage=(df.isnull().sum()/len(df))*100
print("missing_percentage",missing_percentage)

duplicate_percentage=(df.duplicated().sum()/len(df))*100
print(f"duplicate_percentage,{duplicate_percentage:2f}%")

column_missing=(df.isnull().sum()/len(df))*100
print("column_missing",column_missing.round(2))

row_missing=(df.isnull().sum(axis=1)/df.shape[1])*100
print("row_missing",row_missing.round(2))

missing_report=pd.DataFrame({
    "missing_count":df.isnull().sum(),
    "missing_percentage":missing_percentage,

})
missing_report=missing_report[
    missing_report["missing_count"]>0
].sort_values("missing_percentage",ascending=False)

print(missing_report.round(2))

overall=((df.isnull().sum().sum()/df.size)*100)
print(f"Overall Missing Percentage:{overall:.2f}%")

df["Customer_Name"]=df["Customer_Name"].fillna("unknown")
print(df["Customer_Name"].isnull().sum())

df["City"]=df["City"].bfill()
print(df["City"].isnull().sum())

df["Payment_Mode"]=df["Payment_Mode"].bfill()
print(df["Payment_Mode"].isnull().sum())

print("Before:", df.duplicated().sum())
print("before:",df.shape[0])
df.drop_duplicates(inplace=True)

print("After:", df.duplicated().sum())

print("after:",df.shape[0])


df.to_excel("retail_sales_cleaned.xlsx", index=False)

print("Excel file saved successfully!")


#no we are check the outlier detection
df.describe().round(2)


# Outlier Detection

numerica_col = [
    "Quantity",
    "Unit_Price_INR",
    "Sales_INR",
    "Cost_INR",
    "Profit_INR",
    "Shipping_Cost_INR"
]

for col in numerica_col:

    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)

    IQR = q3 - q1
                                                                                                   
    lower = q1 - 1.5 * IQR
    upper = q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) |
        (df[col] > upper)
    ]

    print(
        f"{col}: {len(outliers)} outliers "
        f"({len(outliers)/len(df)*100:.2f}%)"
    )
    #Profit Outliers Inspection
    col="Profit_INR"
    
    q1=df[col].quantile(0.25)
    q3=df[col].quantile(0.75)

    iqr=q3-q1 
    
    lower=q1-1.5*iqr
    upper=q3+1.5*iqr

    profit_outliter=df[(df[col]<lower) | (df[col]>upper)]

    print("lower limit:",lower)
    print("upper limit:",upper)

    print("total outliers:",len(profit_outliter))

    print(profit_outliter[["Order_ID", "Product_Name", "Category",
    "Sales_INR", "Cost_INR", "Profit_INR"]].head(20))

    print("next step:")

    # check positive and negative  profit outliers.
    negative_outliters=profit_outliter[ 
        profit_outliter["Profit_INR"]<lower
    ]
    positive_outliters=profit_outliter[
        profit_outliter["Profit_INR"]>upper
    ]
    print("Negative Profit Outliers:", len(negative_outliters))
    print("Positive Profit Outliers:", len(positive_outliters))

    print("\nhighest profit:")
    print(profit_outliter["Profit_INR"].max())

    print("\nLowest Profit:")
    print(profit_outliter["Profit_INR"].min())

    # check the highest and lowest product 
    print("top 10 highest profit orders:")
    print( profit_outliter.sort_values(by="Profit_INR",ascending=False)
          
        [["Order_ID", "Product_Name", "Category",
       "Sales_INR", "Cost_INR", "Profit_INR"]].head(10))
    
    print("\ntop 10 lowest profit orders:")

    
    print(profit_outliter.sort_values(by="Profit_INR",ascending=True)
           [["Order_ID", "Product_Name", "Category",
            "Sales_INR", "Cost_INR", "Profit_INR"]].head(10))

    # each product in how many difference  to profit  mergin 
    df["Profit_Margin"] = (
    df["Profit_INR"] / df["Sales_INR"]
) * 100

print(
    df.sort_values(
        by="Profit_Margin",
        ascending=False
    )[["Order_ID", "Product_Name",
       "Sales_INR", "Cost_INR",
       "Profit_INR", "Profit_Margin"]].head(10)
)
#each product in how many difference  to lost profit  mergin
print("Top 10 Lowest Profit Margin Orders:")
print(df.sort_values(by="Profit_Margin",ascending=True)[["Order_ID", "Product_Name",
       "Sales_INR", "Cost_INR",
       "Profit_INR", "Profit_Margin"]].head(10))

#Category-wise Profit Analysis
category_profit=df.groupby("Category").agg({
    "Sales_INR": "sum",
    "Cost_INR": "sum",
    "Profit_INR": "sum"
})
category_profit["Profit_Margin"]=(
    category_profit["Profit_INR"]/category_profit["Sales_INR"]
)*100
print(category_profit.round(2))

# check into chart of category
import matplotlib.pyplot as plt 
import seaborn as sns
sns.barplot(
    data=category_profit.reset_index(),
    x="Category",
    y="Profit_Margin"
)

plt.title("Category-wise Profit Margin")
plt.xlabel("Category")
plt.ylabel("Profit Margin (%)")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.show()
#sub category
sub_category_profit=df.groupby("Sub_Category").agg({
    "Sales_INR": "sum",
    "Cost_INR": "sum",
    "Profit_INR": "sum"
})

sub_category_profit["Profit_Margin"]=(sub_category_profit["Profit_INR"]/
                                    sub_category_profit["Sales_INR"])*100
print(sub_category_profit.sort_values("Profit_INR",ascending=False).round(2))
print(sub_category_profit.round(2).to_string())

top_5 = sub_category_profit.sort_values(
    by="Profit_INR",
    ascending=False
).head(5)
print(top_5.round(2).to_string())

bottom_5 = sub_category_profit.sort_values(
    by="Profit_INR",
    ascending=True
).head(5)
print(bottom_5.round(2).to_string())

fig, axes = plt.subplots(1,2, figsize=(14, 5))

# Top 5 Profitable Sub-Categories
sns.barplot(
    data=top_5.reset_index(),
    x="Profit_INR",
    y="Sub_Category",
    ax=axes[0]
)

axes[0].set_title("Top 5 Profitable Sub-Categories")
axes[0].grid(axis="x", linestyle="--", alpha=0.5)

# Bottom 5 Profitable Sub-Categories
sns.barplot(
    data=bottom_5.reset_index(),
    x="Profit_INR",
    y="Sub_Category",
    ax=axes[1]
)

axes[1].set_title("Bottom 5 Profitable Sub-Categories")
axes[1].grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()

# region-wise analysis 
region_analysis=df.groupby("Region").agg({
    "Sales_INR": "sum",
    "Cost_INR": "sum",
    "Profit_INR": "sum"    
})
region_analysis["Profit_Margin"]=(
    region_analysis["Profit_INR"]/
    region_analysis["Sales_INR"]
)*100

print(region_analysis.round(2).to_string())

print(region_analysis.sort_values("Sales_INR",ascending=False).head(5))
print(region_analysis.sort_values("Profit_INR",ascending=False).head(5))

#sales-wise
plt.figure(figsize=(9,5))
sns.barplot(
    data=region_analysis.reset_index(),
    x="Region",
    y="Sales_INR"
)
plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Total Sales (INR)")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.show()

# profit-wise
plt.figure(figsize=(9,5))
sns.barplot(data=region_analysis.reset_index(),
    x="Region",y="Profit_INR")
plt.title("Region-wise profit Analysis")
plt.xlabel("Region")
plt.ylabel("Total profit  (INR)")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.show()

print(region_analysis[["Sales_INR", "Profit_INR", "Profit_Margin"]].round(2))

#customer-wise analysis
customer_segment=(df.groupby("Customer_Segment").agg({
    "Sales_INR": "sum",
    "Cost_INR": "sum",
    "Profit_INR": "sum"   
}))

customer_segment["Profit_Margin"]=(

    customer_segment["Profit_INR"]/customer_segment["Sales_INR"]
)*100
print(customer_segment.round(2).to_string())

# chart visulitation 
fig,axes=plt.subplots(1,2,figsize=(14, 5))

#sales comparison
sns.barplot(data=customer_segment.reset_index(), x="Customer_Segment",
    y="Sales_INR",ax=axes[0])

axes[0].set_title("Segment-wise Sales Analysis")
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

#profit comparison
sns.barplot(data=customer_segment.reset_index(),x="Customer_Segment",y="Profit_INR",ax=axes[1])

axes[1].set_title("Segment-wise Profit Analysis")
axes[1].grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()

# margin-wise
plt.figure(figsize=(8,5))
sns.barplot(data=customer_segment.reset_index(),x="Customer_Segment",
y="Profit_Margin")

plt.title("Customer Segment-wise Profit Margin")
plt.xlabel("Customer Segment")
plt.ylabel("Profit Margin (%)")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()

# pyment-mode analysis 
payment_model=(df.groupby("Payment_Mode").agg({
     "Sales_INR": "sum",
        "Cost_INR": "sum",
        "Profit_INR": "sum"    
     
}))

payment_model["Profit_Margin"]=(
    payment_model["Profit_INR"]/
    payment_model["Sales_INR"]
)*100
print(payment_model.round(2).to_string())

# chart visulization
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Sales Analysis
sns.barplot(
    data=payment_model.reset_index(),
    x="Payment_Mode",
    y="Sales_INR",
    ax=axes[0]
)

axes[0].set_title("Payment Mode-wise Sales")
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

# Profit Analysis
sns.barplot(
    data=payment_model.reset_index(),
    x="Payment_Mode",
    y="Profit_INR",
    ax=axes[1]
)

axes[1].set_title("Payment Mode-wise Profit")
axes[1].grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()

#order-wise analysis 

Order_Status=(df.groupby("Order_Status").agg({
         "Sales_INR": "sum",
        "Cost_INR": "sum",
        "Profit_INR": "sum"   

}))
Order_Status["profit_margin"]=(
    Order_Status["Profit_INR"]/Order_Status["Sales_INR"]
)*100
print(Order_Status.round(2).to_string())

#analysis with chart
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Sales Analysis
sns.barplot(
    data=Order_Status.reset_index(),
    x="Order_Status",
    y="Sales_INR",
    ax=axes[0]
)

axes[0].set_title("Order Status-wise Sales")
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

# Profit Analysis
sns.barplot(
    data=Order_Status.reset_index(),
    x="Order_Status",
    y="Profit_INR",
    ax=axes[1]
)

axes[1].set_title("Order Status-wise Profit")
axes[1].grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()

#Order_Date 
df["Order_Date"]=pd.to_datetime(df["Order_Date"])

#order date into the month analysis 
df["month"]=df["Order_Date"].dt.month_name()

monthly_sales=df.groupby("month").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})
month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order)

print(monthly_sales.round(2).to_string())

fig, axes = plt.subplots(2, 1, figsize=(12, 9))

# Sales Chart
sns.lineplot(
    data=monthly_sales.reset_index(),
    x="month",
    y="Sales_INR",
    marker="o",
    ax=axes[0]
)

axes[0].set_title("Monthly Sales Trend")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

# Profit Chart
sns.lineplot(
    data=monthly_sales.reset_index(),
    x="month",
    y="Profit_INR",
    marker="o",
    ax=axes[1]
)

axes[1].set_title("Monthly Profit Trend")
axes[1].tick_params(axis="x", rotation=45)
axes[1].grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()

#year analysis
# df["Order_Date"]=pd.to_datetime(df["Order_Date"])
df["year"]=df["Order_Date"].dt.year

year_sales=df.groupby("year").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum"
})

print(year_sales.round(2).to_string())

plt.figure(figsize=(12,4))
sns.barplot(data=year_sales.reset_index(),x="year",y="Sales_INR")
plt.title("year-wise sales")
plt.xlabel("year")
plt.ylabel("Total Sales (INR)")
plt.grid(axis="y",linestyle="-",alpha=0.5)
plt.show()

print(df["year"].unique())

#Quarter column 
df["Quarter"]=df["Order_Date"].dt.quarter

quarter_analysis=df.groupby(["year","Quarter"]).agg({
      "Sales_INR": "sum",
    "Profit_INR": "sum"    
})
print(quarter_analysis.round(2).to_string())
# analysis 
plt.figure(figsize=(12, 5))

sns.barplot(
    data=quarter_analysis.reset_index(),
    x="Quarter",
    y="Sales_INR",
    hue="year"
)

plt.title("Quarter-wise Sales Analysis")
plt.xlabel("Quarter")
plt.ylabel("Total Sales (INR)")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()

#day wise analysis 
df["day_name"]=df["Order_Date"].dt.day_name()

day_analysis=df.groupby("day_name").agg({
     "Sales_INR": "sum",
    "Profit_INR": "sum"
})

print(day_analysis.round(2))

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]
day_analysis=day_analysis.reindex(day_order)
print(day_analysis.round(2))

#Day-wise Profit Margin
day_analysis["Profit_Margin"] = (
    day_analysis["Profit_INR"] /
    day_analysis["Sales_INR"]
) * 100
print(day_analysis.round(2))

#Customer-wise Sales aur Profit 
customer_analysis=df.groupby(["Customer_ID", "Customer_Name"]).agg({
     "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Order_ID": "nunique"
})

customer_analysis.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)
print(customer_analysis.head(10).round(2))
top_10__customer = customer_analysis.sort_values(by="Sales_INR", ascending=False).head(10)
print(top_10__customer.round(2).to_string())

bottom_10_customers = customer_analysis.sort_values(
    by="Sales_INR",
    ascending=True
).head(10)
print(bottom_10_customers.round(2).to_string())

#Customer Profit Margin

customer_analysis["Profit_Margin"] = (
    customer_analysis["Profit_INR"] /
    customer_analysis["Sales_INR"]
) * 100

print(customer_analysis.sort_values(
    by="Profit_Margin",
    ascending=True
).head(10).round(2).to_string())

top_profit_margin = customer_analysis.sort_values(
    by="Profit_Margin",
    ascending=False
).head(10)

print(top_profit_margin.round(2).to_string())
#Average Order Value (AOV).
customer_analysis["Average_Order_Value"] = (
    customer_analysis["Sales_INR"] /
    customer_analysis["Total_Orders"]
)

print(
    customer_analysis.sort_values(
        by="Average_Order_Value",
        ascending=False
    ).head(10).round(2).to_string()
)
#Customer Profitability Classification.

customer_analysis["Customer_Type"] = customer_analysis["Profit_INR"].apply(
    lambda x: "Profitable" if x > 0
    else "Loss Making" if x < 0
    else "Break Even"
)

customer_summary = customer_analysis["Customer_Type"].value_counts()

print(customer_summary)

print(
    (customer_summary / len(customer_analysis) * 100).round(2)
)
#Product-wise Analysis
product_analysis = df.groupby(
    ["Product_ID", "Product_Name"]
).agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Quantity": "sum",
    "Order_ID": "nunique"
})

product_analysis.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)
print(product_analysis.head(10).round(2))

top_10_products = product_analysis.sort_values(
    by="Sales_INR",
    ascending=False
).head(10)
print(top_10_products.round(2).to_string())

top_profit_products = product_analysis.sort_values(
    by="Profit_INR",
    ascending=False
).head(10)
print(top_profit_products.round(2).to_string())

top_profit_products = product_analysis.sort_values(
    by="Profit_INR",
    ascending=True
).head(10)

print(top_profit_products.round(2).to_string())

#Product-wise Profit Margin Analysis
product_analysis["Profit_Margin"] = (
    product_analysis["Profit_INR"] /
    product_analysis["Sales_INR"]
) * 100

print(
    product_analysis.sort_values(
        by="Profit_Margin",
        ascending=False
    ).head(10).round(2).to_string()
)

#Shipping Mode-wise Analysis
shipping_analysis = df.groupby("Ship_Mode").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Shipping_Cost_INR": "sum",
    "Order_ID": "nunique"
})

shipping_analysis.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

print(shipping_analysis.round(2))

# Discount-wise Analysis

discount_analysis = df.groupby("Discount").agg({
    "Sales_INR": "sum",
    "Profit_INR": "sum",
    "Quantity": "sum",
    "Order_ID": "nunique"
})

discount_analysis.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

discount_analysis["Profit_Margin"] = (
    discount_analysis["Profit_INR"] /
    discount_analysis["Sales_INR"]
) * 100

print(discount_analysis.round(2).to_string())