# Regional Sales Analysis Dashboard (Power BI)

## Overview
An interactive Power BI dashboard analysing sales and profit across the East, North,
South and West regions, with product, category, discount and payment mode views.

## Tools and Skills
- Power BI Desktop
- Data Visualization and Reporting
- Business Intelligence and Regional Sales Analysis

## Dataset Columns
OrderID, OrderDate, CustomerID, CustomerName, Region, Category, Product,
Quantity, UnitPrice, Discount, Sales, Profit, PaymentMode

## Dashboard Visuals
- Card: Sum of Profit
- Slicer: Region
- Combo chart: Sum of Profit and Count of Product by Quantity
- Column chart: Sum of Sales by Category and Discount
- Pie chart: Count of CustomerName by PaymentMode
- Funnel: Sum of Profit by Product

## Key Insights (East region)
- Total profit: 521.25K
- Laptop is the top product by profit (436.82K, about 84% of the total)
- Phone (53.13K) and Chair (21.27K) come next
- Electronics leads the categories by sales
- Payment modes: Net Banking, Cash, UPI and Card are all used

## SQL (equivalent queries for the dashboard)
The table is assumed to be named sales, with column names as listed above.

```sql
-- Total profit by region
SELECT Region, SUM(Profit) AS total_profit
FROM sales
GROUP BY Region
ORDER BY total_profit DESC;

-- Profit by product (East)
SELECT Product, SUM(Profit) AS total_profit
FROM sales
WHERE Region = 'East'
GROUP BY Product
ORDER BY total_profit DESC;

-- Orders by payment mode
SELECT PaymentMode, COUNT(CustomerName) AS orders
FROM sales
GROUP BY PaymentMode;
```

## Python (equivalent analysis)

```python
import pandas as pd

df = pd.read_csv("sales.csv")

print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False))

pivot = df.pivot_table(index="Category", columns="Discount",
                       values="Sales", aggfunc="sum", fill_value=0)
print(pivot)
```

## Pivot Tables
1. Profit by product: Rows = Product, Values = Sum of Profit, Filter = Region
2. Sales by discount: Rows = Category, Columns = Discount, Values = Sum of Sales
3. Payment modes: Rows = PaymentMode, Values = Count of CustomerName

## Dashboard Screenshot
![Dashboard](dashboard.png)

## Contact
- Name: Sujan U
- Role: Aspiring Data Analyst
- LinkedIn post: https://lnkd.in/p/gB6Vzyvi
