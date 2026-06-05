import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_excel(r"C:\Users\Yashs\Downloads\Dataset for Data Analytics (3).xlsx")

# Convert Date Column
df['Date'] = pd.to_datetime(df['Date'])

# -----------------------------
# 1. Monthly Revenue Trend
# -----------------------------
monthly_sales = df.groupby(df['Date'].dt.month)['TotalPrice'].sum()

plt.figure(figsize=(8,5))
monthly_sales.plot(marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# -----------------------------
# 2. Top 10 Products by Revenue
# -----------------------------
product_revenue = df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=product_revenue.values,
            y=product_revenue.index)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.show()

# -----------------------------
# 3. Order Status Distribution
# -----------------------------
status_count = df['OrderStatus'].value_counts()

plt.figure(figsize=(6,6))
status_count.plot(kind='pie',
                  autopct='%1.1f%%')

plt.title("Order Status Distribution")
plt.ylabel("")
plt.show()

# -----------------------------
# 4. Payment Method Usage
# -----------------------------
payment_count = df['PaymentMethod'].value_counts()

plt.figure(figsize=(8,5))
sns.barplot(x=payment_count.index,
            y=payment_count.values)

plt.title("Payment Method Usage")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.show()

# -----------------------------
# 5. Referral Source Analysis
# -----------------------------
referral_count = df['ReferralSource'].value_counts()

plt.figure(figsize=(8,5))
sns.barplot(x=referral_count.index,
            y=referral_count.values)

plt.title("Referral Source Contribution")
plt.xlabel("Source")
plt.ylabel("Orders")
plt.show()

print("All Visualizations Generated Successfully")