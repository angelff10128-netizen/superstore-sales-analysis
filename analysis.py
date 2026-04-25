import pandas as pd
import matplotlib.pyplot as plt

# ============================================
# 🛒 Superstore Sales Analysis
# ============================================
# Dataset  : Superstore Sales
# Source   : Kaggle
# Tools    : Python, Pandas, Matplotlib
# Author   : Sharda Goutam
# Date     : April 2026
# ============================================

# ── Load Data ──
df = pd.read_csv(r'C:\Users\Admin\Desktop\New folder\ecommerce_project\superstore_project\train.csv', encoding='latin1')

# ── Explore ──
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:")
print(df.isnull().sum())

# ── Data Cleaning ──
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

print("\nData cleaned successfully!")
print("Shape:", df.shape)
print(df.head())

#----------------------------------------------------------------------
# 1. Which region has the highest sales? (Bar Chart)
# 2. Which category sells the most? (Pie Chart)
# 3. Which sub-category has the highest sales? (Horizontal Bar Chart)
# 4. What is the sales trend over the years? (Line Chart)
# 5. Which customer segment drives the most revenue? (Bar Chart)
# 6. What is the sales distribution? (Histogram)
#------------------------------------------------------------------------


# anlaysis 1: sales by region
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).reset_index()
print("\n── Sales by Region ──")
print(region_sales)


plt.figure(figsize=(8, 5))
plt.bar(region_sales['Region'], region_sales['Sales'], color='skyblue', edgecolor='black')
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.savefig('chart1.png')
plt.show()

#analysis 2: sales by category
category_sales = df.groupby('Category')['Sales'].sum().reset_index()
print("\n── Sales by Category ──")
print(category_sales)

plt.figure(figsize=(7, 7))
plt.pie(category_sales['Sales'], labels=category_sales['Category'], autopct='%1.1f%%', startangle=140, colors=['steelblue', 'coral', 'lightgreen'], shadow=True, explode=[0.1, 0, 0])
plt.title('Sales by Category')
plt.axis('equal')
plt.savefig('chart2.png')
plt.show()

# top 10 sub-categories by sales
subcat_sales = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10).reset_index()
print("\n── Top 10 Sub-Categories by Sales ──")
print(subcat_sales)

plt.figure(figsize=(10, 6))
plt.barh(subcat_sales['Sub-Category'], subcat_sales['Sales'], color='lightcoral', edgecolor='black')
plt.title('Top 10 Sub-Categories by Sales')
plt.xlabel('Total Sales')
plt.gca().invert_yaxis()
plt.grid(axis='x')
plt.savefig('chart3.png')
plt.show()


# yealy sales trend
yearly_sales = df.groupby('Year')['Sales'].sum()

plt.figure(figsize=(8, 5))
plt.plot(yearly_sales.index, yearly_sales.values,
         color='steelblue', linewidth=2, marker='o')
plt.title('Yearly Sales Trend', fontsize=14, fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Total Sales ($)')

plt.xticks([2015, 2016, 2017, 2018])  

plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('chart4_yearly_sales.png')
plt.show()

# sales by customer segment
segment_sales = df.groupby('Segment')['Sales'].sum().reset_index()
print("\n── Sales by Customer Segment ──")
segment_sales['Sales'] = segment_sales['Sales'].round(2)
print(segment_sales)

plt.figure(figsize=(8, 5))
plt.bar(segment_sales['Segment'], segment_sales['Sales'], color='lightseagreen', edgecolor='black')
plt.title('Total Sales by Customer Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.savefig('chart5.png')
plt.show()

# sales distribution
plt.hist(df['Sales'], bins=20, color='lightblue', edgecolor='black')
plt.title('Sales Distribution')
plt.xlabel('Sales ($)')
plt.ylabel('Frequency')
plt.xlim(0, 5000)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.savefig('chart6_sales_distribution.png')
plt.show()
