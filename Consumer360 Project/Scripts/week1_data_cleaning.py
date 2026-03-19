import pandas as pd

# 1. Load the Raw Data
df = pd.read_csv('consumer360_raw_retail_transactions_10300_rows.csv')

# 2. Data Cleaning
# Remove rows where CustomerID is null (Critical for Segmentation)
df_cleaned = df.dropna(subset=['CustomerID']).copy()

# Remove Negative UnitPrices (Data entry errors)
df_cleaned = df_cleaned[df_cleaned['UnitPrice'] > 0]

# Convert OrderDate to Standard Datetime format
df_cleaned['OrderDate'] = pd.to_datetime(df_cleaned['OrderDate'])

# 3. Feature Engineering
# Create TotalRevenue column for Monetary calculation later
df_cleaned['TotalRevenue'] = df_cleaned['Quantity'] * df_cleaned['UnitPrice']

# 4. Creating the Star Schema (Normalization)

# Dimension Table: Customer
dim_customer = df_cleaned[['CustomerID', 'City', 'Country']].drop_duplicates()

# Dimension Table: Product
dim_product = df_cleaned[['ProductID', 'ProductName', 'Category']].drop_duplicates()

# Fact Table: Sales
fact_sales = df_cleaned[['OrderID', 'CustomerID', 'ProductID', 'Quantity', 'UnitPrice', 'TotalRevenue', 'OrderDate']]

# 5. Exporting for Next Week
dim_customer.to_csv('DimCustomer.csv', index=False)
dim_product.to_csv('DimProduct.csv', index=False)
fact_sales.to_csv('FactSales.csv', index=False)

print("Week 1 Tasks Completed Successfully!")
print(f"Cleaned Records: {len(df_cleaned)}")
print(f"Unique Customers: {len(dim_customer)}")