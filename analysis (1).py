import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
east = df[df["Region"] == "East"]

pivot = east.pivot_table(index="Product", values="Profit", aggfunc="sum")
pivot = pivot.sort_values("Profit", ascending=False)
pivot["Share %"] = 100 * pivot["Profit"] / pivot["Profit"].sum()
print(pivot.round(2))

# Save the pivot table as an image
cells = [[f"{p:,.0f}", f"{s:.2f}%"] for p, s in zip(pivot["Profit"], pivot["Share %"])]
fig, ax = plt.subplots(figsize=(7, 0.45 * (len(pivot) + 2)))
ax.axis("off")
ax.set_title("Profit by Product (East)")
table = ax.table(cellText=cells, rowLabels=pivot.index,
                 colLabels=["Sum of Profit", "Share %"], loc="center")
table.scale(1, 1.5)
plt.savefig("pivot_table.png", dpi=200, bbox_inches="tight")
