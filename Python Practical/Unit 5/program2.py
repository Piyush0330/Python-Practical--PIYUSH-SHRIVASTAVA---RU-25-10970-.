# Unit 5 - Question 5.3
# Business Analytics Dashboard

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ],
    "Revenue": [50000,55000,60000,58000,65000,70000,
                75000,72000,80000,85000,90000,95000],
    "Expenses": [30000,32000,35000,34000,38000,40000,
                 42000,41000,45000,47000,50000,52000],
    "Ad_Spend": [5000,6000,5500,7000,7500,8000,
                 8500,9000,9500,10000,11000,12000]
}

df = pd.DataFrame(data)

df["Profit"] = df["Revenue"] - df["Expenses"]

print("Business Data:\n", df)

categories = {
    "Electronics": 40000,
    "Clothing": 30000,
    "Food": 25000,
    "Furniture": 20000
}

order_values = [
    500, 700, 800, 900, 1000,
    1200, 1500, 1800, 2000, 2200,
    2500, 2800, 3000, 3500, 4000
]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

axes[0, 0].plot(
    df["Month"], df["Revenue"],
    marker="o", label="Revenue"
)

axes[0, 0].plot(
    df["Month"], df["Expenses"],
    marker="o", label="Expenses"
)

axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_ylabel("Amount")
axes[0, 0].legend()
axes[0, 0].grid()

axes[0, 1].scatter(
    df["Ad_Spend"], df["Profit"]
)

axes[0, 1].set_title("Advertisement vs Profit")
axes[0, 1].set_xlabel("Advertisement Spend")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].grid()

axes[1, 0].bar(
    categories.keys(), categories.values()
)

axes[1, 0].set_title("Category Wise Sales")
axes[1, 0].set_ylabel("Sales")
axes[1, 0].tick_params(axis="x", rotation=15)

axes[1, 1].hist(
    order_values, bins=5, edgecolor="black"
)

axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].grid()

fig.suptitle("Executive Business Analytics Dashboard")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=300)
plt.show()

print("\nDashboard saved successfully!")
