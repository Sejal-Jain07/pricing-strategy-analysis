import pandas as pd


# load dataset
df = pd.read_excel(r"C:\Users\sejal\OneDrive\Documents\sejal\Data analyst\Pricing Strategy Analysis\01_Dataset.xlsx")

# data inspection
print(df.shape) 
print(df.columns)
print(df.info())

print(df.isna().sum()) #find missing values

'''print(df["Invoice"].nunique())
print(df["StockCode"].nunique())
print(df["Description"].nunique())
print(df["Quantity"].nunique())
print(df["InvoiceDate"].nunique())
print(df["Price"].nunique())
print(df["Customer ID"].nunique())
print(df["Country"].nunique())'''

for column in df.columns: #loop for above code
    print(column, df[column].nunique()) 

print(df.duplicated().sum()) #find duplicate values

print("Negative Quantity:", (df["Quantity"] < 0).sum()) # here we are checking quantity and price should not be zero or negative
print("Zero Quantity:", (df["Quantity"] == 0).sum())
print("Negative Price:", (df["Price"] < 0).sum())
print("Zero Price:", (df["Price"] == 0).sum())

print(df["Invoice"].str.startswith('C').sum()) # understand invoice pattern
print(((df["Invoice"].str.startswith('C')) & (df["Quantity"] < 0)).sum())
print(((df["Quantity"] < 0) & (~df["Invoice"].str.startswith('C', na=False))).sum()) # ~ This means not
print(df[(df["Quantity"] < 0) & (~df["Invoice"].str.startswith('C', na=False))]) 
print(((df["Quantity"] < 0) & (~df["Invoice"].str.startswith('C', na=False)) & (df["Price"] == 0)).sum())

invoice_frequency = df.groupby("Invoice").size()
print(invoice_frequency)

invoice_category = pd.cut(
    invoice_frequency,
    bins=[0, 1, 5, float('inf')],
    labels=['Single-line', 'Small', 'Large'],
    include_lowest=True
)
print(invoice_category.value_counts())

print(df["StockCode"].str.isdigit().sum()) # inspect stockcode
print(df["StockCode"].str.contains(r"[A-Za-z]", na=False).sum())
print(df.loc[df["StockCode"].str.contains(r"[A-Za-z]", na=False), "StockCode"].unique())
print(df.loc[df["StockCode"].str.contains(r"[A-Za-z]", na=False),"StockCode"].nunique())

description_check = df.groupby("StockCode")["Description"].nunique() #Check whether one StockCode has multiple descriptions
print((description_check > 1).sum())

multiple_descriptions = description_check[description_check > 1].index
print(
    df[df["StockCode"].isin(multiple_descriptions)]
    [["StockCode", "Description"]]
    .drop_duplicates()
    .head(20)
)

print(
    df[df["StockCode"] == description_check[description_check > 1].index[0]]
    [["StockCode", "Description"]]
    .drop_duplicates()
)

for code in multiple_descriptions[1:6]: #inspect first five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[6:11]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[11:16]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[16:21]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[21:26]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[26:36]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[36:46]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[46:56]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[56:66]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[66:76]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

for code in multiple_descriptions[76:86]: #inspect next five stock code
    print(f"\nStockCode: {code}")
    print(
        df.loc[df["StockCode"] == code, "Description"]
        .drop_duplicates()
        .to_list()
    )

description_spaces = (
    df["Description"].notna() &
    (df["Description"] != df["Description"].str.strip())
)
print(description_spaces.sum())

print("Question mark:", df["Description"].str.contains(r"\?", na=False).sum()) #count descriptions containing placeholder text such as ? and missing
print("Missing text:", df["Description"].str.contains("missing", case=False, na=False).sum())

keywords = ["damaged", "damages", "checked", "counted", "given away"]

for word in keywords: #identify descriptions containing words such as damaged, damages, checked, counted, and given away
    count = df["Description"].str.contains(
        word, case=False, na=False
    ).sum()
    print(f"{word}: {count}")

print("Numeric-only descriptions:", # check whether descriptions contain numeric-only values or very short text that may not represent proper product names
      df["Description"].str.strip().str.isdigit().sum()) 
print("Descriptions with 1–2 characters:",
      df["Description"].str.strip().str.len().between(1, 2).sum())

short_descriptions = df[
    df["Description"].str.strip().str.len().between(1, 2)
]
print(short_descriptions["Description"].value_counts())

import re
symbol_descriptions = df[
    df["Description"].notna() &
    ~df["Description"].str.contains(
        r"^[A-Za-z0-9 ]+$",
        regex=True,
        na=False
    )
]
print("Rows containing special characters:", len(symbol_descriptions))
print(symbol_descriptions["Description"].value_counts().head(20))

short_descriptions = df[
    df["Description"].notna() &
    df["Description"].str.strip().str.len().between(3, 5)
]
print("Rows with 3–5 character descriptions:", len(short_descriptions))
print(short_descriptions["Description"].value_counts().head(30))

print("Customer ID available:", df["Customer ID"].notna().sum())
print("Customer ID missing:", df["Customer ID"].isna().sum())
print("Unique customers:", df["Customer ID"].nunique())

missing_customer = df[df["Customer ID"].isna()]
print(missing_customer["Country"].value_counts().head(10))

missing_customer = df[df["Customer ID"].isna()]
print(
    "Missing Customer ID with C prefix:",
    missing_customer["Invoice"].str.startswith("C", na=False).sum()
)
print(
    "Missing Customer ID without C prefix:",
    (~missing_customer["Invoice"].str.startswith("C", na=False)).sum()
)

missing_customer = df[df["Customer ID"].isna()]
print("Positive quantities:",
      (missing_customer["Quantity"] > 0).sum())
print("Negative quantities:",
      (missing_customer["Quantity"] < 0).sum())
print("Zero quantities:",
      (missing_customer["Quantity"] == 0).sum())

missing_customer = df[df["Customer ID"].isna()]
print("Zero-price transactions:",
      (missing_customer["Price"] == 0).sum())
print("Positive-price transactions:",
      (missing_customer["Price"] > 0).sum())
print("Negative-price transactions:",
      (missing_customer["Price"] < 0).sum())

missing_customer = df[df["Customer ID"].isna()]
print("Earliest date:", missing_customer["InvoiceDate"].min())
print("Latest date:", missing_customer["InvoiceDate"].max())

missing_customer = df[df["Customer ID"].isna()]
print(
    missing_customer["InvoiceDate"]
    .dt.to_period("M")
    .value_counts()
    .sort_index()
)
monthly_total = df.groupby(
    df["InvoiceDate"].dt.to_period("M")
).size()
monthly_missing = missing_customer.groupby(
    missing_customer["InvoiceDate"].dt.to_period("M")
).size()
monthly_missing_percentage = (
    monthly_missing / monthly_total * 100
)
print(monthly_missing_percentage.round(2))

country_total = df.groupby("Country").size()
country_missing = missing_customer.groupby("Country").size()
country_missing_percentage = (
    country_missing / country_total * 100
)
print(country_missing_percentage.sort_values(ascending=False).round(2))

print("Total unique invoices:", df["Invoice"].nunique())
print("Invoices starting with C:",
      df["Invoice"].str.startswith("C", na=False).sum())
print("Invoices without C prefix:",
      (~df["Invoice"].str.startswith("C", na=False)).sum())

cancelled_invoices = df[
    df["Invoice"].str.startswith("C", na=False)
]
print("Unique C-prefix invoices:",
      cancelled_invoices["Invoice"].nunique())

print("Invoices containing letters:",
      df["Invoice"].str.contains(r"[A-Za-z]", na=False).sum())
print("Invoices containing spaces:",
      df["Invoice"].str.contains(r"\s", na=False).sum())

letter_invoices = df[
    df["Invoice"].str.contains(r"[A-Za-z]", na=False) &
    ~df["Invoice"].str.startswith("C", na=False)
]
print(letter_invoices["Invoice"].value_counts())

print(letter_invoices[
    ["Invoice", "StockCode", "Description",
     "Quantity", "Price", "InvoiceDate",
     "Customer ID", "Country"]
])

print(letter_invoices[
    ["Invoice", "Description", "Quantity",
     "Price", "InvoiceDate"]
].to_string(index=False))

print("Rows with StockCode B:",
      (df["StockCode"] == "B").sum())
print("Unique invoices with StockCode B:",
      df[df["StockCode"] == "B"]["Invoice"].nunique())

print(
    "StockCodes containing letters:",
    df["StockCode"].str.contains(r"[A-Za-z]", na=False).sum()
)

print(
    "Unique StockCodes containing letters:",
    df.loc[
        df["StockCode"].str.contains(r"[A-Za-z]", na=False),
        "StockCode"
    ].nunique()
)

print(df["StockCode"].str.contains(r"[A-Za-z]", na=False).sum())

alpha_stockcodes = df.loc[
    df["StockCode"].str.contains(r"[A-Za-z]", na=False),
    "StockCode"
].unique()
print(alpha_stockcodes[:30])

print(
    df[df["StockCode"] == "POST"][
        ["StockCode", "Description", "Quantity", "Price"]
    ].drop_duplicates()
)

print(
    df[df["StockCode"] == "DOT"][
        ["StockCode", "Description", "Quantity", "Price"]
    ].drop_duplicates()
)

print(df["StockCode"].value_counts().loc[["POST", "DOT"]])

letter_only_codes = df[
    df["StockCode"].str.fullmatch(r"[A-Za-z]+", na=False)
]
print(letter_only_codes["StockCode"].value_counts())

print(
    letter_only_codes.groupby("StockCode")["Description"]
    .unique()
)

special_codes = ["M", "m", "D", "S", "ADJUST", "AMAZONFEE"]
print(
    df[df["StockCode"].isin(special_codes)]
    [["Invoice", "StockCode", "Description", "Quantity", "Price"]]
    .head(20)
)

print(
    df[df["StockCode"].isin(special_codes)]
    .groupby("StockCode")
    .agg(
        Rows=("StockCode", "size"),
        Positive_Qty=("Quantity", lambda x: (x > 0).sum()),
        Negative_Qty=("Quantity", lambda x: (x < 0).sum()),
        Zero_Qty=("Quantity", lambda x: (x == 0).sum())
    )
)

remaining_codes = ["DCGSLBOY", "DCGSLGIRL", "DCGSSBOY", "DCGSSGIRL", "GIFT"]

print(
    df[df["StockCode"].isin(remaining_codes)]
    [["Invoice", "StockCode", "Description", "Quantity", "Price"]]
    .drop_duplicates()
    .head(30)
)

print(
    df[df["StockCode"].isin(remaining_codes)]
    .groupby("StockCode")
    .agg(
        Rows=("Price", "size"),
        Unique_Prices=("Price", "nunique"),
        Minimum_Price=("Price", "min"),
        Maximum_Price=("Price", "max"),
        Zero_Price_Rows=("Price", lambda x: (x == 0).sum()),
        Positive_Price_Rows=("Price", lambda x: (x > 0).sum())
    )
)

print(
    df[df["StockCode"].isin(["DCGSSBOY", "DCGSSGIRL"])]
    .groupby(["StockCode", "Price"])
    .size()
)

print(
    df[df["StockCode"].isin(["POST", "DOT"])]
    .groupby(["StockCode", "Quantity"])
    .agg(
        Rows=("Price", "size"),
        Unique_Prices=("Price", "nunique"),
        Min_Price=("Price", "min"),
        Max_Price=("Price", "max")
    )
)

print(
    df[
        df["StockCode"].isin(["POST", "DOT"]) &
        (df["Quantity"] >= 100)
    ][["Invoice", "StockCode", "Description", "Quantity", "Price"]]
)

print(
    df[df["StockCode"].isin(
        ["ADJUST", "AMAZONFEE", "D", "M", "m", "S"]
    )]
    .groupby("StockCode")
    .agg(
        Rows=("Price", "size"),
        Unique_Prices=("Price", "nunique"),
        Min_Price=("Price", "min"),
        Max_Price=("Price", "max"),
        Zero_Price_Rows=("Price", lambda x: (x == 0).sum()),
        Negative_Price_Rows=("Price", lambda x: (x < 0).sum())
    )
)

print(
    df[df["Price"] < 0][
        ["Invoice", "StockCode", "Description", "Quantity", "Price",
         "InvoiceDate", "Customer ID", "Country"]
    ]
)

zero_price = df[df["Price"] == 0]
print("Total zero-price rows:", len(zero_price))
print("\nMost frequent descriptions:")
print(zero_price["Description"].value_counts(dropna=False).head(20))

print(
    zero_price["StockCode"]
    .value_counts()
    .head(20)
)

zero_price_codes = ["46000M", "22423", "84016", "22950", "22469"]

print(
    zero_price[
        zero_price["StockCode"].isin(zero_price_codes)
    ][["Invoice", "StockCode", "Description", "Quantity", "Price"]]
)

zero_price_codes = ["22423", "84016", "22950", "22469"]

print(
    zero_price[
        zero_price["StockCode"].isin(zero_price_codes)
    ][["Invoice", "StockCode", "Description", "Quantity", "Price"]]
)

print(df["StockCode"].dtype)
print(
    df.loc[
        df["StockCode"].astype(str).isin(["22423", "84016", "22950", "22469"]),
        ["StockCode", "Description", "Quantity", "Price"]
    ].head(20)
)

print(
    df[
        df["StockCode"].isin(["22423", "84016", "22950", "22469"]) &
        (df["Price"] == 0)
    ][["Invoice", "StockCode", "Description", "Quantity", "Price"]]
)

zero_price = df[df["Price"] == 0].copy()

print("Zero-price rows:", len(zero_price))

print(
    zero_price["StockCode"]
    .value_counts()
    .head(20)
)

print(
    zero_price[
        zero_price["StockCode"].isin(["22423", "84016", "22950", "22469"])
    ][["Invoice", "StockCode", "Description", "Quantity", "Price"]]
)

for code in ["22423", "84016", "22950", "22469"]:
    print(
        repr(code),
        zero_price["StockCode"].astype(str).str.strip().eq(code).sum()
    )

print(
    zero_price[
        zero_price["StockCode"].astype(str).str.strip().isin(
            ["22423", "84016", "22950", "22469"]
        )
    ][["Invoice", "StockCode", "Description", "Quantity", "Price"]]
)

print(zero_price["Quantity"].value_counts().sort_index())

print("Negative quantity:", (zero_price["Quantity"] < 0).sum()) #summarizing the quantity patterns
print("Positive quantity:", (zero_price["Quantity"] > 0).sum())
print("Zero quantity:", (zero_price["Quantity"] == 0).sum())
print("Minimum quantity:", zero_price["Quantity"].min())
print("Maximum quantity:", zero_price["Quantity"].max())
print("Median quantity:", zero_price["Quantity"].median())

print(zero_price["Invoice"].astype(str).str.startswith("C").value_counts())

print("Missing Customer ID:", zero_price["Customer ID"].isna().sum())
print("Available Customer ID:", zero_price["Customer ID"].notna().sum())

print(
    zero_price[zero_price["Customer ID"].notna()]
    [["Invoice", "StockCode", "Description", "Quantity",
      "Price", "Customer ID", "Country"]]
    .to_string(index=False)
)

customer_zero = zero_price[zero_price["Customer ID"].notna()]
print(customer_zero.groupby("Invoice").size().sort_values(ascending=False))

print(customer_zero["Country"].value_counts())

print("First transaction:", customer_zero["InvoiceDate"].min())
print("Last transaction:", customer_zero["InvoiceDate"].max())
print(customer_zero["InvoiceDate"].dt.to_period("M").value_counts().sort_index())

print("Unique customers:", customer_zero["Customer ID"].nunique())
print(customer_zero["Customer ID"].value_counts().head(10))

zero_price_customer_ids = customer_zero["Customer ID"].unique()

paid_records = df[
    df["Customer ID"].isin(zero_price_customer_ids) &
    (df["Price"] > 0)
]
print("Paid transaction rows:", len(paid_records))
print("Customers with paid transactions:",
      paid_records["Customer ID"].nunique())

paid_customer_ids = paid_records["Customer ID"].unique()
customers_without_paid = set(zero_price_customer_ids) - set(paid_customer_ids)
print("Customers without paid transactions:", customers_without_paid)

print(
    customer_zero[
        customer_zero["Customer ID"].isin([14827, 14103])
    ][["Invoice", "StockCode", "Description", "Quantity",
       "Price", "Customer ID", "Country"]]
)

print(df["Quantity"].describe()) #Overall Quantity distribution

print(
    df.nlargest(10, "Quantity")[
        ["Invoice", "StockCode", "Description", "Quantity",
         "Price", "Customer ID", "Country"]
    ].to_string(index=False)
)

print(
    df.nsmallest(10, "Quantity")[
        ["Invoice", "StockCode", "Description", "Quantity",
         "Price", "Customer ID", "Country"]
    ].to_string(index=False)
)

print("Quantity above 100:", (df["Quantity"] > 100).sum())
print("Quantity below -100:", (df["Quantity"] < -100).sum())

extreme_quantity = df[
    (df["Quantity"] > 100) | (df["Quantity"] < -100)
]
print(extreme_quantity["Country"].value_counts().head(10))

print("Extreme positive quantities:")
print(
    df[df["Quantity"] > 100]["Country"]
    .value_counts()
    .head(10)
)
print("\nExtreme negative quantities:")
print(
    df[df["Quantity"] < -100]["Country"]
    .value_counts()
    .head(10)
)

print("Extreme positive quantity with zero price:",
      ((df["Quantity"] > 100) & (df["Price"] == 0)).sum())
print("Extreme positive quantity with positive price:",
      ((df["Quantity"] > 100) & (df["Price"] > 0)).sum())
print("Extreme negative quantity with zero price:",
      ((df["Quantity"] < -100) & (df["Price"] == 0)).sum())
print("Extreme negative quantity with positive price:",
      ((df["Quantity"] < -100) & (df["Price"] > 0)).sum())

extreme_negative_paid = df[
    (df["Quantity"] < -100) & (df["Price"] > 0)
]
print(
    extreme_negative_paid[
        ["Invoice", "StockCode", "Description", "Quantity",
         "Price", "Customer ID", "Country"]
    ].head(15).to_string(index=False)
)

print(
    extreme_negative_paid["Invoice"]
    .astype(str)
    .str.startswith("C", na=False)
    .value_counts()
)

print("Missing Customer ID:",
      extreme_negative_paid["Customer ID"].isna().sum())
print("Available Customer ID:",
      extreme_negative_paid["Customer ID"].notna().sum())

print(
    extreme_negative_paid[
        extreme_negative_paid["Customer ID"].isna()
    ][["Invoice", "StockCode", "Description", "Quantity",
       "Price", "Country"]]
)

extreme_negative_zero = df[
    (df["Quantity"] < -100) & (df["Price"] == 0)
]

print(
    extreme_negative_zero["Invoice"]
    .astype(str)
    .str.startswith("C", na=False)
    .value_counts()
)

print(
    extreme_negative_zero["Customer ID"]
    .isna()
    .value_counts()
)

print(
    extreme_negative_zero[
        ["Invoice", "StockCode", "Description", "Quantity", "Country"]
    ].head(15).to_string(index=False)
)

print(extreme_negative_zero["Country"].value_counts())

print("Earliest date:", extreme_negative_zero["InvoiceDate"].min())
print("Latest date:", extreme_negative_zero["InvoiceDate"].max())

monthly_counts = (
    extreme_negative_zero["InvoiceDate"]
    .dt.to_period("M")
    .value_counts()
    .sort_index()
)
print(monthly_counts.to_string())

print("Unique invoices:", extreme_negative_zero["Invoice"].nunique())

print("Unique StockCodes:", extreme_negative_zero["StockCode"].nunique())

# # Clean the dataset (convert customerID datatype)
# df['Customer ID'] = df['Customer ID'].astype('Int64')
# print(df.info())