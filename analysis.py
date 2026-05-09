import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('sales.csv')

print("Dataset loaded! Shape:", df.shape)

# 1. Total sales by Product line
print("\n--- Sales by Product Line ---")
product_sales = df.groupby('Product line')['Total'].sum().sort_values(ascending=False)
print(product_sales)

# 2. Total sales by Branch
print("\n--- Sales by Branch ---")
branch_sales = df.groupby('Branch')['Total'].sum().sort_values(ascending=False)
print(branch_sales)

# 3. Average rating by Product line
print("\n--- Average Rating by Product Line ---")
ratings = df.groupby('Product line')['Rating'].mean().sort_values(ascending=False)
print(ratings)

# 4. Chart 1 - Sales by Product Line
plt.figure(figsize=(10, 5))
product_sales.plot(kind='bar', color='steelblue')
plt.title('Total Sales by Product Line')
plt.xlabel('Product Line')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('sales_by_product.png')
plt.show()
print("Chart 1 saved!")

# 5. Chart 2 - Sales by Branch
plt.figure(figsize=(6, 5))
branch_sales.plot(kind='bar', color=['green','orange','red'])
plt.title('Total Sales by Branch')
plt.xlabel('Branch')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig('sales_by_branch.png')
plt.show()
print("Chart 2 saved!")

print("\nAnalysis Complete!")