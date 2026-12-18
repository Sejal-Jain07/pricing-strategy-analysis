import pandas as pd
import numpy as np

df = pd.read_excel(
    r"C:\Users\sejal\OneDrive\Documents\sejal\Data analyst\Pricing Strategy Analysis\01_Dataset.xlsx"
)

print(df.shape)
print(df.head())

cleaned_df = df.copy()
print("Duplicates before cleaning:", cleaned_df.duplicated().sum())

cleaned_df = cleaned_df.drop_duplicates()
print("Duplicates after cleaning:", cleaned_df.duplicated().sum())
print("Shape after removing duplicates:", cleaned_df.shape)

print("Missing values before cleaning:")
print(cleaned_df.isnull().sum())

cleaned_df["Description"] = cleaned_df["Description"].fillna("Unknown")
print("Missing values after handling:")
print(cleaned_df.isnull().sum())

cleaned_df["Description"] = (
    cleaned_df["Description"].str.strip().str.upper()
)
print(cleaned_df["Description"].head(10))

special_codes = [
    "POST", "DOT", "M", "D", "ADJUST",
    "AMAZONFEE", "S", "PADS", "B", "GIFT"
]
special_transactions = cleaned_df[
    cleaned_df["StockCode"].astype(str).str.upper().isin(special_codes)
]
print("Special transaction rows:", len(special_transactions))
print(special_transactions["StockCode"].value_counts())

product_sales_df = cleaned_df[
    ~cleaned_df["StockCode"].astype(str).str.upper().isin(special_codes)
].copy()
print("Original cleaned rows:", len(cleaned_df))
print("Special transaction rows:", len(special_transactions))
print("Product analysis rows:", len(product_sales_df))

sales_df = product_sales_df[
    product_sales_df["Quantity"] > 0
].copy()
returns_df = product_sales_df[
    product_sales_df["Quantity"] < 0
].copy()
print("Sales records:", len(sales_df))
print("Negative quantity records:", len(returns_df))
print("Zero quantity records:", (product_sales_df["Quantity"] == 0).sum())

sales_df["Revenue"] = sales_df["Quantity"] * sales_df["Price"]
returns_df["Revenue"] = returns_df["Quantity"] * returns_df["Price"]
print("Total sales revenue:", sales_df["Revenue"].sum())
print("Total returns/adjustments value:", returns_df["Revenue"].sum())
print("Net revenue:", 
      sales_df["Revenue"].sum() + returns_df["Revenue"].sum())

top_products = (
    sales_df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    )
    .sort_values("Total_Revenue", ascending=False)
    .head(10)
)
print(top_products.to_string())

top_quantity_products = (
    sales_df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    )
    .sort_values("Total_Quantity", ascending=False)
    .head(10)
)
print(top_quantity_products.to_string())

sales_df["Month"] = sales_df["InvoiceDate"].dt.to_period("M")
monthly_revenue = (
    sales_df.groupby("Month")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)
print(monthly_revenue.to_string())

product_pricing = (
    sales_df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    )
)
product_pricing["Average_Selling_Price"] = (
    product_pricing["Total_Revenue"] /
    product_pricing["Total_Quantity"]
)
print(
    product_pricing.sort_values(
        "Average_Selling_Price", ascending=False
    ).head(10).to_string()
)

price_variation = (
    sales_df.groupby(["StockCode", "Description"])["Price"]
    .agg(["count", "min", "max", "mean", "std"])
    .reset_index()
)
price_variation["Price_Range"] = (
    price_variation["max"] - price_variation["min"]
)
print(
    price_variation.sort_values(
        "Price_Range", ascending=False
    ).head(10).to_string(index=False)
)

# cleaned_df.to_excel(
#     r"C:\Users\sejal\OneDrive\Documents\sejal\Data analyst\Pricing Strategy Analysis\Online_Retail_II_Cleaned.xlsx",
#     index=False
# )
# print("Cleaned Excel file saved successfully!")

sales_df = df[
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
]
print("Sales rows:", len(sales_df))
print("Gross sales:", (sales_df["Quantity"] * sales_df["Price"]).sum())

print("Total rows:", len(df))
print("Positive quantity:", (df["Quantity"] > 0).sum())
print("Positive price and quantity:", ((df["Quantity"] > 0) & (df["Price"] > 0)).sum())

sales_df = cleaned_df[
    (cleaned_df["Quantity"] > 0) &
    (cleaned_df["Price"] > 0)
]
print("Total rows:", len(cleaned_df))
print("Sales rows:", len(sales_df))
print("Gross sales:", (sales_df["Quantity"] * sales_df["Price"]).sum())