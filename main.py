from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent
ships = pd.read_csv(folder / "ships.csv")
results = folder / "results"
results.mkdir(exist_ok=True)

ships["Name"] = ships["Name"].str.strip().str.upper()
ships["Length"] = pd.to_numeric(ships["Length"], errors="coerce")
ships["DWT"] = pd.to_numeric(ships["DWT"], errors="coerce")
ships = ships.dropna(subset=["Name", "Length", "DWT"])
ships = ships[ships["Name"] != ""]
ships = ships[ships["Length"] > 0]
ships = ships[ships["DWT"] > 0]
ships = ships.drop_duplicates("Name")
ships = ships.sort_values("Length")

length = ships["Length"]
dwt = ships["DWT"]
print("Records:", len(ships))
for column in ["Length", "DWT"]:
    values = ships[column]
    print(column, "minimum:", values.min())
    print(column, "average:", round(values.mean(), 2))
    print(column, "maximum:", values.max())

print("Pearson correlation:", round(length.corr(dwt), 4))

stop = int(length.max()) + 51
limits = range(0, stop, 50)
ships["Length range (m)"] = pd.cut(length, limits, right=False)
groups = ships.groupby("Length range (m)", observed=True)["DWT"]
summary = groups.agg(["count", "mean"]).round(2)
print(summary)
summary.to_csv(results / "length_groups.csv")

# 5. Plot one point per ship.
plt.scatter(length, dwt, color="teal", alpha=0.6)
plt.title("Bulk carriers by length and deadweight")
plt.xlabel("Length overall (m)")
plt.ylabel("Deadweight (tonnes)")
plt.grid(alpha=0.3)
plt.savefig(results / "scatter_plot.png", dpi=180, bbox_inches="tight")
plt.close()

# 6. Plot the average DWT for each length group.
summary["mean"].plot.bar(color="teal", rot=0)
plt.title("Average deadweight by length group")
plt.xlabel("Length overall (m)")
plt.ylabel("Mean deadweight (tonnes)")
plt.grid(axis="y", alpha=0.3)
plt.savefig(results / "bar_chart.png", dpi=180, bbox_inches="tight")
plt.close()
