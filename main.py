from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Keep the input and outputs next to this script.
folder = Path(__file__).parent
results = folder / "results"
results.mkdir(exist_ok=True)
ships = pd.read_csv(folder / "ships.csv")

# Clean the measurements and keep one record per name.
ships["Name"] = ships["Name"].str.strip().str.upper()
for column in ["Length", "DWT"]:
    ships[column] = pd.to_numeric(ships[column], errors="coerce")
ships = ships.dropna(subset=["Name", "Length", "DWT"])
ships = ships[(ships.Name != "") & (ships.Length > 0) & (ships.DWT > 0)]
ships = ships.drop_duplicates("Name").sort_values("Length")

# Summarize the sample and measure the linear relationship.
print("Records:", len(ships))
print(ships[["Length", "DWT"]].agg(["min", "mean", "max"]).round(2))
r = ships["Length"].corr(ships["DWT"])
print("Pearson correlation:", round(r, 4))

# A ship exactly 200 m long belongs in the 200–250 m group.
edges = range(0, int(ships.Length.max()) + 51, 50)
ships["Length range (m)"] = pd.cut(ships.Length, edges, right=False)
groups = ships.groupby("Length range (m)", observed=True)["DWT"].agg(["count", "mean"])
print(groups.round(2))
groups.round(2).to_csv(results / "length_groups.csv")

plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(ships.Length, ships.DWT, color="#006b82", alpha=0.65)
ax.set(title="Bulk carriers by length and deadweight", xlabel="Length overall (m)",
       ylabel="Deadweight (tonnes)")
ax.yaxis.set_major_formatter("{x:,.0f}")
fig.savefig(results / "scatter_plot.png", dpi=180, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4.5))
labels = [f"{b.left}–<{b.right}\nn = {n}" for b, n in zip(groups.index, groups["count"])]
bars = ax.bar(labels, groups["mean"], color="#097b79", width=0.65)
ax.bar_label(bars, labels=[f"{v:,.0f}" for v in groups["mean"]], padding=4)
ax.set(title="Average deadweight by length group", xlabel="Length overall (m)",
       ylabel="Mean deadweight (tonnes)")
ax.yaxis.set_major_formatter("{x:,.0f}")
ax.margins(y=0.15)
fig.savefig(results / "bar_chart.png", dpi=180, bbox_inches="tight")
plt.close(fig)
