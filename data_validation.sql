CREATE DATABASE PricingStrategyDB;

USE PricingStrategyDB;
GO

SELECT COUNT(*) AS TotalRows
FROM dbo.OnlineRetailCleaned;

SELECT TOP 10 *
FROM dbo.OnlineRetailCleaned;

SELECT
COUNT(*) AS TotalRows,
COUNT(DISTINCT Invoice) AS UniqueInvoices,
COUNT(DISTINCT StockCode) AS UniqueStockCodes,
COUNT(*) - COUNT([Customer ID]) AS MissingCustomerIDs
FROM dbo.OnlineRetailCleaned;

SELECT 
COUNT(*) AS ReturnRows,
SUM(ABS(Quantity)) AS TotalReturnedQuantity
FROM dbo.OnlineRetailCleaned
WHERE Quantity < 0;

SELECT
SUM(Quantity * Price) AS NetRevenue
FROM dbo.OnlineRetailCleaned;

SELECT SUM(Quantity * Price) AS GrossSales
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0;

SELECT
COUNT(*) AS ZeroPriceRows,
SUM(Quantity) AS ZeroPriceQuantity
FROM dbo.OnlineRetailCleaned
WHERE Price = 0;

SELECT
COUNT(*) AS NegativePriceRows,
SUM(Quantity * Price) AS NegativePriceValue
FROM dbo.OnlineRetailCleaned
WHERE Price < 0;

SELECT *
FROM dbo.OnlineRetailCleaned
WHERE Price < 0;

SELECT
Invoice,
StockCode,
Description,
Quantity,
Price,
Quantity * Price AS Revenue
FROM dbo.OnlineRetailCleaned
WHERE Description LIKE '%BAD DEBT%';

SELECT
SUM(Quantity * Price) AS AdjustedGrossSales
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
AND Description NOT LIKE '%BAD DEBT%';

SELECT
SUM(Quantity * Price) AS BadDebtValue
FROM dbo.OnlineRetailCleaned
WHERE Description LIKE '%BAD DEBT%';

SELECT
COUNT(*) AS SalesRows,
SUM(Quantity * Price) AS PositivePriceSales
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
AND Price > 0;

SELECT
COUNT(*) AS TotalRows,
SUM(CASE WHEN Quantity IS NULL THEN 1 ELSE 0 END) AS MissingQuantity,
SUM(CASE WHEN Price IS NULL THEN 1 ELSE 0 END) AS MissingPrice
FROM dbo.OnlineRetailCleaned;

SELECT
COUNT(*) AS PositiveQuantityRows,
SUM(CASE WHEN Price > 0 THEN 1 ELSE 0 END) AS PositivePriceRows,
SUM(CASE WHEN Price <= 0 THEN 1 ELSE 0 END) AS ZeroOrNegativePriceRows
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0;

SELECT
YEAR(InvoiceDate) AS SalesYear,
MONTH(InvoiceDate) AS SalesMonth,
SUM(Quantity * Price) AS MonthlyRevenue
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
AND Price > 0
GROUP BY
YEAR(InvoiceDate),
MONTH(InvoiceDate)
ORDER BY
SalesYear,
SalesMonth;

SELECT
Country,
SUM(Quantity * Price) AS TotalRevenue
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
AND Price > 0
GROUP BY Country
ORDER BY TotalRevenue DESC;

SELECT TOP 10
    StockCode,
    Description,
    SUM(Quantity * Price) AS TotalRevenue
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
GROUP BY
    StockCode,
    Description
ORDER BY TotalRevenue DESC;

SELECT TOP 10
    StockCode,
    Description,
    SUM(Quantity) AS TotalQuantitySold
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
  AND StockCode NOT IN ('M', 'DOT', 'POST')
GROUP BY
    StockCode,
    Description
ORDER BY
    TotalQuantitySold DESC;

WITH MonthlySales AS (
    SELECT
        DATEFROMPARTS(YEAR(InvoiceDate), MONTH(InvoiceDate), 1) AS SalesMonth,
        SUM(Quantity * Price) AS MonthlyRevenue
    FROM dbo.OnlineRetailCleaned
    WHERE Quantity > 0
      AND Price > 0
    GROUP BY
        YEAR(InvoiceDate),
        MONTH(InvoiceDate)
)
SELECT
    SalesMonth,
    MonthlyRevenue,
    LAG(MonthlyRevenue) OVER (ORDER BY SalesMonth) AS PreviousMonthRevenue,
    ROUND(
        (MonthlyRevenue - LAG(MonthlyRevenue) OVER (ORDER BY SalesMonth))
        * 100.0 / NULLIF(LAG(MonthlyRevenue) OVER (ORDER BY SalesMonth), 0),
        2
    ) AS GrowthPercentage
FROM MonthlySales
ORDER BY SalesMonth;

SELECT TOP 10
    [Customer ID],
    COUNT(DISTINCT Invoice) AS TotalOrders,
    SUM(Quantity * Price) AS TotalRevenue
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
  AND [Customer ID] IS NOT NULL
GROUP BY [Customer ID]
ORDER BY TotalRevenue DESC;

SELECT TOP 10
    StockCode,
    Description,
    AVG(Price) AS AverageSellingPrice,
    MIN(Price) AS MinimumPrice,
    MAX(Price) AS MaximumPrice,
    SUM(Quantity) AS TotalQuantitySold
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
  AND StockCode NOT IN ('M', 'DOT', 'POST')
GROUP BY
    StockCode,
    Description
ORDER BY AverageSellingPrice DESC;

SELECT TOP 10
    StockCode,
    Description,
    AVG(Price) AS AverageSellingPrice,
    MIN(Price) AS MinimumPrice,
    MAX(Price) AS MaximumPrice,
    SUM(Quantity) AS TotalQuantitySold
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
  AND StockCode NOT IN (
      'M', 'DOT', 'POST', 'AMAZONFEE',
      'ADJUST', 'ADJUST2', 'D', 'S',
      'PADS', 'B', 'GIFT'
  )
GROUP BY
    StockCode,
    Description
ORDER BY AverageSellingPrice DESC;

SELECT
    StockCode,
    Description,
    COUNT(*) AS TransactionRows,
    SUM(Quantity) AS TotalQuantity
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
  AND (
      StockCode LIKE '%[_]%'
      OR StockCode NOT LIKE '%[0-9]%'
  )
GROUP BY
    StockCode,
    Description
ORDER BY TransactionRows DESC;

SELECT TOP 10
    StockCode,
    Description,
    AVG(Price) AS AverageSellingPrice,
    MIN(Price) AS MinimumPrice,
    MAX(Price) AS MaximumPrice,
    SUM(Quantity) AS TotalQuantitySold
FROM dbo.OnlineRetailCleaned
WHERE Quantity > 0
  AND Price > 0
  AND StockCode NOT IN (
      'M', 'DOT', 'POST', 'AMAZONFEE',
      'ADJUST', 'ADJUST2', 'D', 'S',
      'PADS', 'B', 'GIFT', 'BANK CHARGES'
  )
  AND StockCode NOT LIKE 'gift[_]%'
GROUP BY
    StockCode,
    Description
ORDER BY AverageSellingPrice DESC;