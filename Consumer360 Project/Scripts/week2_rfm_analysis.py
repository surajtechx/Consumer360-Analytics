import pandas as pd
import datetime as dt

# 1. Load the FactSales data
df = pd.read_csv('FactSales.csv')
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# 2. RFM Calculation
# Aaj ki date (Analysis date) - Hum data ki last date ke ek din baad ki date lenge
snapshot_date = df['OrderDate'].max() + dt.timedelta(days=1)

rfm = df.groupby('CustomerID').agg({
    'OrderDate': lambda x: (snapshot_date - x.max()).days, # Recency
    'OrderID': 'count',                                   # Frequency
    'TotalRevenue': 'sum'                                 # Monetary
})

# Rename columns
rfm.columns = ['Recency', 'Frequency', 'Monetary']

# 3. RFM Scoring (1 to 5 scale)
# 5 is best, 1 is worst
rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5])

# Combined Score
rfm['RFM_Group'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
rfm['Total_Score'] = rfm[['R_Score', 'F_Score', 'M_Score']].sum(axis=1)

# 4. Customer Segmentation Logic
def assign_segment(df):
    score = df['Total_Score']
    if score >= 13:
        return 'Champions'
    elif score >= 10:
        return 'Loyal Customers'
    elif score >= 7:
        return 'At Risk'
    else:
        return 'Hibernating/Lost'

rfm['Segment'] = rfm.apply(assign_segment, axis=1)

# 5. Save the results
rfm.to_csv('Customer_Segments.csv')
print("Week 2: RFM Analysis Completed!")
print(rfm['Segment'].value_counts())