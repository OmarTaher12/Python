import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ----------------- Pandas: إنشاء DataFrame -----------------
data = {
    "Product": ["A", "B", "C", "D", "E"],
    "Price": [100, 150, 200, 130, 170],
    "Quantity": [10, 5, 8, 12, 7]
}

df = pd.DataFrame(data)
print("DataFrame:")
print(df)

# تنظيف البيانات
df = df.drop_duplicates()
df = df.dropna()
df = df.reset_index(drop=True)

# ----------------- NumPy: عمليات رياضية -----------------
df["Total"] = df["Price"] * df["Quantity"]
average_price = np.mean(df["Price"])
max_quantity = np.max(df["Quantity"])
min_quantity = np.min(df["Quantity"])
sum_total = np.sum(df["Total"])

print("\nAverage Price:", average_price)
print("Max Quantity:", max_quantity)
print("Min Quantity:", min_quantity)
print("Sum of Total:", sum_total)

# ----------------- Matplotlib: فيجوالايزيشن -----------------
# Bar chart
plt.figure(figsize=(8,5))
plt.bar(df["Product"], df["Total"], color="skyblue")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.title("Total Sales per Product")
plt.show()

# Scatter plot
plt.figure(figsize=(8,5))
plt.scatter(df["Price"], df["Quantity"], color="green")
plt.xlabel("Price")
plt.ylabel("Quantity")
plt.title("Price vs Quantity")
plt.show()

# Pie chart
category_counts = df["Product"].value_counts()
plt.figure(figsize=(6,6))
plt.pie(category_counts, labels=category_counts.index, autopct="%1.1f%%", colors=plt.cm.Pastel1.colors)
plt.title("Product Distribution")
plt.show()

# Line plot
plt.figure(figsize=(8,5))
plt.plot(df["Product"], df["Total"], marker="o", linestyle="-", color="red")
plt.xlabel("Product")
plt.ylabel("Total")
plt.title("Line Plot of Total Sales")
plt.show()
