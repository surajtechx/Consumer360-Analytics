import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# 1. Dono files load karo
fact_sales = pd.read_csv('FactSales.csv')
dim_product = pd.read_csv('DimProduct.csv')

# 2. FactSales aur DimProduct ko Merge karo taaki Humein Name mil sake
# Hum 'ProductID' ke zariye dono ko jod rahe hain
df = pd.merge(fact_sales, dim_product[['ProductID', 'ProductName']], on='ProductID')

# 3. Data ko Basket format mein badlo
basket = (df.groupby(['OrderID', 'ProductName'])['Quantity']
          .sum().unstack().reset_index().fillna(0)
          .set_index('OrderID'))

# 4. Numbers ko 0 aur 1 mein badlo (Basket Encoding)
def encode_units(x):
    if x <= 0:
        return 0
    else:
        return 1

# Note: Naye Pandas mein applymap ki jagah map use hota hai, hum safe side dono handle karenge
try:
    basket_sets = basket.applymap(encode_units)
except AttributeError:
    basket_sets = basket.map(encode_units)

# 5. Apriori Algorithm chalao (Minimum 1% orders mein saath hone chahiye)
frequent_itemsets = apriori(basket_sets, min_support=0.01, use_colnames=True)

# 6. Association Rules banao
if not frequent_itemsets.empty:
    rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)
    
    # Results save karo
    rules = rules.sort_values('lift', ascending=False)
    rules.to_csv('Product_Associations.csv', index=False)

    print("Week 2: Market Basket Analysis Completed Successfully!")
    print(f"Total {len(rules)} combinations found.")
    print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head())
else:
    print("Koi strong pattern nahi mila. Try lowering min_support.")