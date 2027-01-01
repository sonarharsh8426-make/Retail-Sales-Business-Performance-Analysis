# Retail Sales & Business Performance Analysis

## Project Overview

This project focuses on analyzing retail sales data to understand business performance, customer behavior, product performance, and profitability.

The goal is to transform raw retail transaction data into meaningful business insights using Python, Pandas, NumPy, Matplotlib, Seaborn, and Power BI.

The project includes data cleaning, exploratory data analysis (EDA), data visualization, and an interactive Power BI dashboard to support data-driven business decisions.


## Business Objectives

The main objectives of this project are:

- Analyze overall retail sales and business performance.
- Identify top-performing and loss-making products.
- Understand customer purchasing behavior and profitability.
- Evaluate sales and profit across different regions and categories.
- Analyze the impact of discounts on business profitability.
- Identify sales and profit trends over different time periods.
- Build an interactive Power BI dashboard for business performance monitoring.

## Tools & Technologies

 Tool  / Purpose 

 Python / Data analysis and data processing 
 Pandas / Data cleaning and manipulation 
 NumPy /Numerical operations 
 Matplotlib / Data visualization 
 Seaborn / Statistical data visualization 
 Power BI / Interactive dashboard development 
 Microsoft /Excel  Dataset storage and inspection 
 VS Code /Python development environment 

 ## Dataset Description

The dataset contains retail transaction records with information about customers, products, sales, discounts, shipping, payments, and profits.

**Dataset Details:**
- Original Records: 12,018
- Records After Duplicate Removal: 12,000
- Total Columns: 23
- Data Format: Excel (.xlsx)

**Important Features:**
- Order Information: Order_ID, Order_Date, Ship_Date
- Customer Information: Customer_ID, Customer_Name, Customer_Segment
- Product Information: Product_ID, Product_Name, Category, Sub_Category
- Sales Information: Quantity, Unit_Price_INR, Sales_INR, Discount
- Financial Information: Cost_INR, Profit_INR, Shipping_Cost_INR
- Other Information: Region, State, City, Ship_Mode, Payment_Mode, Order_Status

## Data Cleaning & Preprocessing

The raw dataset was cleaned and prepared using Python and Pandas.

**Data Cleaning Steps:**

1. Checked missing values in all columns.
2. Handled missing values:
   - Customer_Name: Replaced missing values with "unknown".
   - City: Filled missing values using backward fill.
   - Payment_Mode: Filled missing values using backward fill.
3. Identified and removed duplicate records.
4. Converted and handled date columns for analysis.
5. Checked numerical columns for outliers using the IQR method.

**Data Quality Results:**
- Original Records: 12,018
- Duplicate Records Removed: 18
- Final Records: 12,000
- Missing values were handled before analysis.
- Outliers were identified and analyzed, not automatically deleted.

## Exploratory Data Analysis (EDA)

After cleaning the dataset, exploratory data analysis was performed using Python, Pandas, NumPy, Matplotlib, and Seaborn.

**Analysis Performed:**

1. Overall Sales and Profit Analysis
2. Year-wise and Quarter-wise Sales Trends
3. Monthly and Daily Sales Analysis
4. Category-wise and Sub-category-wise Performance
5. Region-wise and State-wise Sales Analysis
6. Customer Segment Analysis
7. Payment Mode Analysis
8. Shipping Mode Analysis
9. Product-wise Sales and Profit Analysis
10. Discount vs Profit Analysis
11. Profitable and Loss-Making Customer Analysis
12. Outlier Detection using IQR Method

The analysis helped identify business performance patterns, profitable categories, loss-making products, and customer behavior.

## Key Business Insights

- Total sales reached approximately ₹28.90 crore, with total profit of ₹57.78 lakh and an overall profit margin of 2.00%.
- Technology generated the highest sales, but its profit margin was only 1.30%.
- Office Supplies achieved the highest category profit margin at 11.69%.
- The West region recorded the highest sales and a profit margin of 3.03%.
- Laptops generated the highest sub-category sales but recorded an overall loss of approximately ₹22.17 lakh.
- Accessories achieved the highest sub-category profit margin at 28.48%.
- UPI was the leading payment mode by sales, while Debit Card had the highest profit margin at 3.04%.
- Higher discount groups were associated with lower profit margins in this dataset.

## Power BI Dashboard

An interactive Power BI dashboard was developed to monitor retail sales, customer behavior, product performance, and business profitability.

The dashboard contains five pages:

1. **Executive Overview** – Overall business KPIs and performance summary.
2. **Sales Analysis** – Sales trends and performance across regions, categories, and time periods.
3. **Product Analysis** – Product sales, profits, and loss-making products.
4. **Customer Analysis** – Customer purchasing behavior and profitability.
5. **Profitability Analysis** – Profit margins, discount impact, regional profitability, and loss-making products.

**Dashboard Features:**
- Interactive date range slicer.
- KPI cards for important business metrics.
- Dynamic charts and visualizations.
- Cross-page filtering.
- Navigation between dashboard pages.

## Dashboard Screenshots

### 1. Executive Overview
![Executive Overview](power%20bi/overall.jpg)

### 2. Sales Analysis
![Sales Analysis](power%20bi/sales%20analysis.jpg)

### 3. Product Analysis
![Product Analysis](power%20bi/product%20analysis.jpg)

### 4. Customer Analysis
![Customer Analysis](power%20bi/customer_analysis.png)

### 5. Profitability Analysis
![Profitability Analysis](power%20bi/profitbility_analysis.png)

## Business Recommendations

Based on the analysis, the following business recommendations can help improve retail performance:

1. **Improve Product Profitability:** Review the pricing and cost structure of loss-making products, especially laptops.
2. **Optimize Discount Strategies:** Set appropriate discount limits to reduce the risk of negative profit margins.
3. **Focus on High-Profit Categories:** Explore opportunities to increase sales of Office Supplies and Accessories.
4. **Improve Regional Performance:** Investigate the reasons behind the low profit margin in the East region.
5. **Monitor Payment Performance:** Analyze the low profit margin associated with Cash on Delivery transactions.
6. **Track Business Performance:** Regularly monitor sales, profit margins, customer behavior, and product performance through the Power BI dashboard.

## Project Structure

```text
Retail Sales & Business Performance Analysis/
│
├── data/
│   ├── Retail_Sales_Analysis_Dataset.xlsx
│   └── retail_sales_cleaned.xlsx
│
├── src/
│   ├── main.py
│   └── visualization.py
│
├── power bi/
│   ├── overall.jpg
│   ├── sales analysis.jpg
│   ├── product analysis.jpg
│   ├── customer analysis.png
│   ├── profitbility analysis.png
│   └── Retail_Sales_Business_Performance_Dashboard.pbix
│
└── README.md

## How to Run the Project

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>

cd "Retail Sales & Business Performance Analysis"

pip install pandas numpy matplotlib seaborn openpyxl

python src/main.py

python src/visualization.py

## Conclusion

This project provided practical experience in data cleaning, exploratory data analysis, data visualization, and business intelligence.

Using Python and Power BI, raw retail transaction data was transformed into meaningful business insights.

The interactive dashboard helps understand sales performance, customer behavior, product profitability, and areas that need business improvement.

This project demonstrates practical skills in data analysis, problem-solving, and data-driven decision-making.V
