# Ship length vs. deadweight tonnage

How much can a bulk carrier’s length tell us about the weight it can carry? This introductory marine engineering project uses Python, pandas and Matplotlib to explore **128 published vessel records**.

**Longer ships generally have higher deadweight in this sample.** The Pearson correlation is **0.9742**. Even so, two ships listed at 300 m, TAUNTON and CAPE BROLGA, differ by **25,658 tonnes** of deadweight. Length alone cannot give an exact capacity.

![Scatter plot of length overall and deadweight. Points rise in clusters, with a gap between 245 and 290 metres.](results/scatter_plot.png)

Each point represents one record. Several points overlap because ships can share very similar dimensions. The upward trend appears steeper among the largest vessels. A high correlation measures the strength of the linear association, but the clusters and gaps make it hard to justify a constant increase in tonnes per metre.

## Measurements and data

- **Length overall (LOA)** measures the ship from its foremost to its aftermost point, in metres.
- **Deadweight tonnage (DWT)** measures carrying capacity in metric tonnes. It includes cargo, fuel, fresh water, stores and other variable loads. Actual cargo weight can be lower.

[ships.csv](ships.csv) contains four columns, `Name`, `Length`, `DWT` and `Source`. The [source notes](SOURCES.md) link to the original tables from UPC, Chellaram Shipping, d’Amico Dry Cargo and MetaCAD. No measurements were simulated.

| Measurement | Minimum | Mean | Maximum |
| --- | ---: | ---: | ---: |
| LOA (m) | 166.63 | 240.72 | 362.00 |
| DWT (tonnes) | 26,428 | 121,015.70 | 400,694 |

## How average DWT changes with length

![Mean DWT rises across five 50-metre groups. The last group contains only two ships.](results/bar_chart.png)

| LOA (m) | Records | Mean DWT (tonnes) |
| --- | ---: | ---: |
| 150 to <200 | 55 | 44,237.05 |
| 200 to <250 | 24 | 86,027.79 |
| 250 to <300 | 13 | 185,633.77 |
| 300 to <350 | 34 | 228,805.15 |
| 350 to <400 | 2 | 399,845.50 |

Each group includes its lower limit and excludes its upper limit. For example, a 300 m ship belongs to the fourth group. On the chart, `[150, 200)` means 150 m up to but excluding 200 m.

**Limits of the sample.** MetaCAD contributes its largest listed ships, while the other sources cover smaller vessels. There are no observations strictly between 245 and 290 m. The final group averages just two ships. These choices can affect the correlation and limit how well the results describe the world fleet. Beam, draft and hull form could help explain differences at similar lengths.

## Run locally

Use Python 3.11 or newer. Clone the repository with an account that has access, or download the ZIP and open a terminal in the extracted folder.

```sh
git clone https://github.com/AryaTavana/Ship-Length-vs-Dwt.git
cd Ship-Length-vs-Dwt
```

### macOS or Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## How the script works

1. [main.py](main.py) reads the CSV, standardizes names and converts the measurements to numbers.
2. It drops incomplete rows and nonpositive measurements, keeps the first row for each name and sorts by length. All 128 input records pass these checks. A name can change, so this cannot guarantee unique vessel identities.
3. It prints the minimum, mean, maximum and Pearson correlation, then groups records into 50 m intervals.
4. It writes [the group statistics](results/length_groups.csv), [the scatter plot](results/scatter_plot.png) and [the bar chart](results/bar_chart.png) to `results/`. Each run replaces those files. The input CSV stays unchanged.

To reproduce the published result, check the terminal for `Records: 128` and `Pearson correlation: 0.9742`. The script runs offline after installation.
