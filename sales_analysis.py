import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("sales.csv")

# Show data
print("\nSales Data:\n", data)

# Total sales
total = data["Sales"].sum()
print("\nTotal Sales:", total)

# Best product
best = data.loc[data["Sales"].idxmax()]
print("\nBest Product:", best["Product"])

# Average sales
avg = data["Sales"].mean()
print("\nAverage Sales:", avg)

# Plot graph
data.plot(x="Product", y="Sales", kind="bar")

plt.title("Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.savefig("sales_output.png")  # Save image
plt.show()