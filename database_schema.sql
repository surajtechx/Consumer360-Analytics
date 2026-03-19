-- ************************************************************
-- Project: Consumer360 - Customer Segmentation & CLV Engine
-- Task: Week 1 - Data Engineering & Star Schema Setup
-- ************************************************************

-- 1. Database banana (Agar nahi banaya hai)
CREATE DATABASE IF NOT EXISTS consumer360_db;
USE consumer360_db;

-- 2. Star Schema: DimCustomer Table (Unique Customers)
-- Isme customer ki location ki details hogi
CREATE TABLE IF NOT EXISTS DimCustomer (
    CustomerID VARCHAR(50) PRIMARY KEY,
    City VARCHAR(100),
    Country VARCHAR(100)
);

-- 3. Star Schema: DimProduct Table (Unique Products)
-- Isme product category ki details hogi
CREATE TABLE IF NOT EXISTS DimProduct (
    ProductID VARCHAR(50) PRIMARY KEY,
    ProductName VARCHAR(200),
    Category VARCHAR(100)
);

-- 4. Star Schema: FactSales Table (Main Transactions)
-- Isme sales ki saari numeric details aur Foreign Keys hongi
CREATE TABLE IF NOT EXISTS FactSales (
    OrderID INT PRIMARY KEY,
    CustomerID VARCHAR(50),
    ProductID VARCHAR(50),
    Quantity INT,
    UnitPrice DECIMAL(10, 2),
    TotalRevenue DECIMAL(10, 2),
    OrderDate DATE,
    -- Relationships (Foreign Keys)
    CONSTRAINT fk_customer FOREIGN KEY (CustomerID) REFERENCES DimCustomer(CustomerID),
    CONSTRAINT fk_product FOREIGN KEY (ProductID) REFERENCES DimProduct(ProductID)
);

-- 5. Data Cleaning Logic (Production Ready)
-- Aise records hatana jinka UnitPrice zero ya negative ho
DELETE FROM FactSales WHERE UnitPrice <= 0;

-- Aise records hatana jinka CustomerID null ho (Validation)
DELETE FROM FactSales WHERE CustomerID IS NULL;

-- Insights Query: Check Top 5 Products by Revenue
SELECT ProductID, SUM(TotalRevenue) as Revenue
FROM FactSales
GROUP BY ProductID
ORDER BY Revenue DESC
LIMIT 5;