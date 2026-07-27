import io
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------
# 1. Load Customer Dataset & Analyze Purchasing Behavior
# ---------------------------------------------------------
customer_data = """CustomerID,Name,Age,Gender,Location,PurchaseCount,TotalSpend,PreferredCategory
C001,Alice Smith,25,Female,New York,12,2400,Electronics
C002,Bob Jones,42,Male,California,5,850,Clothing
C003,Charlie Brown,31,Male,Texas,18,3600,Electronics
C004,Diana Prince,55,Female,New York,8,1900,Home & Kitchen
C005,Ethan Hunt,28,Male,California,22,4500,Electronics
C006,Fiona Gallagher,36,Female,Texas,4,600,Clothing
C007,George Clark,48,Male,New York,15,3100,Home & Kitchen
C008,Hannah Abbott,22,Female,California,10,1800,Clothing
C009,Ian Malcolm,50,Male,Texas,14,2900,Home & Kitchen
C010,Julia Roberts,29,Female,New York,25,5200,Electronics
"""

df_cust = pd.read_csv(io.StringIO(customer_data))

# ---------------------------------------------------------
# 2. Segment Customers Based on Spend & buying Behavior
# ---------------------------------------------------------
def segment_customer(row):
    if row['TotalSpend'] >= 3000:
        return 'High-Value VIP'
    elif row['TotalSpend'] >= 1500:
        return 'Mid-Tier Frequent'
    else:
        return 'Low-Spend Occasional'

df_cust['CustomerSegment'] = df_cust.apply(segment_customer, axis=1)

# Group aggregations
segment_summary = df_cust.groupby('CustomerSegment').agg(
    Customer_Count=('CustomerID', 'count'),
    Avg_Spend=('TotalSpend', 'mean'),
    Total_Revenue=('TotalSpend', 'sum')
).reset_index()

loc_summary = df_cust.groupby('Location').agg(
    Customer_Count=('CustomerID', 'count'),
    Total_Revenue=('TotalSpend', 'sum'),
    Avg_Spend=('TotalSpend', 'mean')
).reset_index()

cat_summary = df_cust.groupby('PreferredCategory').agg(
    Total_Purchases=('PurchaseCount', 'sum'),
    Total_Revenue=('TotalSpend', 'sum')
).reset_index()

# Print Analytical Output
print("=== CUSTOMER SEGMENT SUMMARY ===")
print(segment_summary)
print("\n=== LOCATION BREAKDOWN ===")
print(loc_summary)

# ---------------------------------------------------------
# 3. Visual Dashboard Report
# ---------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('TASK 4: CUSTOMER DATA ANALYSIS DASHBOARD', fontsize=16, fontweight='bold', y=0.98)

# 1. Total Revenue by Customer Segment
sns.barplot(data=segment_summary, x='CustomerSegment', y='Total_Revenue', ax=axes[0, 0], palette='viridis')
axes[0, 0].set_title('1. Revenue Contribution by Segment', fontweight='bold')
axes[0, 0].set_ylabel('Total Revenue ($)')
for p in axes[0, 0].patches:
    axes[0, 0].annotate(f'${p.get_height():,.0f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                        ha='center', va='bottom', fontsize=10, xytext=(0, 3), textcoords='offset points')

# 2. Revenue by Geographic Location
sns.barplot(data=loc_summary, x='Location', y='Total_Revenue', ax=axes[0, 1], palette='magma')
axes[0, 1].set_title('2. Revenue by Customer Location', fontweight='bold')
axes[0, 1].set_ylabel('Total Revenue ($)')
for p in axes[0, 1].patches:
    axes[0, 1].annotate(f'${p.get_height():,.0f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                        ha='center', va='bottom', fontsize=10, xytext=(0, 3), textcoords='offset points')

# 3. Revenue Share by Preferred Category
axes[1, 0].pie(cat_summary['Total_Revenue'], labels=cat_summary['PreferredCategory'], autopct='%1.1f%%', startangle=140, colors=['#3498db', '#e74c3c', '#2ecc71'])
axes[1, 0].set_title('3. Preferred Product Category Share', fontweight='bold')

# 4. Age vs Total Spend Scatter Plot
sns.scatterplot(data=df_cust, x='Age', y='TotalSpend', hue='CustomerSegment', style='Gender', s=150, ax=axes[1, 1], palette='Set1')
axes[1, 1].set_title('4. Customer Age vs. Total Spend', fontweight='bold')
axes[1, 1].set_xlabel('Age')
axes[1, 1].set_ylabel('Total Spend ($)')
axes[1, 1].grid(True, linestyle='--', alpha=0.5)

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('task4_customer_dashboard.png', dpi=300)
plt.show()