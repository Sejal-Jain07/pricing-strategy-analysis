# Pricing Strategy Analysis

## Project Overview
This project analyses retail transaction data to understand sales performance, revenue trends, product performance, customer behaviour, and geographical sales distribution.

The objective is to generate meaningful business insights using Python, SQL Server, and Power BI to support data-driven business decisions.

## Tools & Technologies
- **Python:** Pandas, NumPy, Data Cleaning and Exploratory Data Analysis
- **SQL Server:** Data validation, aggregation, and business analysis
- **Power BI:** Data modelling, DAX measures, and interactive dashboard
- **Dataset:** Online Retail II

## Dataset Information
The project uses the Online Retail II dataset, containing retail transactions with information such as:
- Invoice number
- Product stock code and description
- Quantity
- Invoice date
- Product price
- Customer ID
- Country

The cleaned dataset contains **518,596 records**.

## Project Workflow

### 1. Python – Data Cleaning and EDA
- Inspected the dataset structure and data types.
- Removed duplicate records.
- Handled missing product descriptions.
- Standardised product descriptions.
- Identified returns and unusual transactions.
- Prepared the cleaned dataset for SQL analysis.

### 2. SQL Server – Data Analysis
- Imported and validated the cleaned dataset.
- Analysed monthly revenue and growth.
- Identified top-performing products.
- Analysed country-wise revenue.
- Examined customer purchasing behaviour.
- Analysed product pricing patterns.

### 3. Power BI – Dashboard Development
- Connected Power BI to SQL Server.
- Created a Calendar table and data relationships.
- Developed DAX measures.
- Designed an interactive dashboard with KPI cards and charts.

## Key Business Insights
- Total gross sales revenue: **£10.27 million**.
- The United Kingdom contributed approximately **85.8%** of total gross sales.
- November 2010 recorded the highest monthly revenue in the dataset.
- March 2010 recorded the strongest month-over-month revenue growth.
- REGENCY CAKESTAND 3 TIER was the highest-revenue product among the analysed products.
- Customer purchasing patterns showed differences in order frequency and revenue contribution.

## Project Files
- `python/` – Python scripts for data inspection, cleaning, and EDA.
- `sql/` – SQL queries for data validation and analysis.
- `power-bi/` – Power BI dashboard.
- `