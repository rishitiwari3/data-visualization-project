import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("data/sales_data.csv")

# Set style
sns.set(style="whitegrid")

# 1. Sales by Product
plt.figure()
sns.barplot(x="Product", y="Sales", data=data)
plt.title("Sales by Product")
plt.savefig("visuals/sales_by_product.png")
plt.show()

# 2. Profit by Region
plt.figure()
sns.barplot(x="Region", y="Profit", data=data)
plt.title("Profit by Region")
plt.savefig("visuals/profit_by_region.png")
plt.show()

# 3. Sales Trend over Time
plt.figure()
sns.lineplot(x="Date", y="Sales", data=data)
plt.title("Sales Trend Over Time")
plt.xticks(rotation=45)
plt.savefig("visuals/sales_trend.png")
plt.show()

# 4. Sales Distribution
plt.figure()
sns.histplot(data["Sales"], bins=5)
plt.title("Sales Distribution")
plt.savefig("visuals/sales_distribution.png")
plt.show()
