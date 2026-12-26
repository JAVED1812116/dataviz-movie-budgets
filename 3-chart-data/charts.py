import pandas as pd
import matplotlib.pyplot as plt

note = "Source: Wikidata. Data licence: CC0 1.0. Tool: matplotlib."

def save(name, title):
    plt.title(title)
    plt.figtext(0.01, 0.01, note, fontsize=8)
    plt.tight_layout(rect=(0, 0.04, 1, 1))
    plt.savefig(f"3-chart-data/{name}.png", dpi=200)
    plt.close()

# Q1: budget vs return
q1 = pd.read_csv("3-chart-data/q1.csv")
plt.figure(figsize=(10, 6))
plt.scatter(q1.budget_usd, q1.return_ratio, s=15, alpha=0.5)
plt.xscale("log")
plt.yscale("log")
plt.xticks([1e6, 1e7, 1e8], ["$1M", "$10M", "$100M"])
plt.yticks([0.01, 0.1, 1, 10, 100], ["0.01×", "0.1×", "1×", "10×", "100×"])
plt.axhline(1, color="grey", linestyle="--", linewidth=1)
plt.xlabel("Budget in USD (log scale)")
plt.ylabel("Box office / budget (log scale)")
save("q1_scatter", "Bigger budgets do not guarantee better returns")

# Q3: median return by year
q3 = pd.read_csv("3-chart-data/q3.csv")
few = q3[q3.films < 15]
plt.figure(figsize=(10, 6))
plt.plot(q3.year, q3.median_return, marker="o")
plt.scatter(few.year, few.median_return, color="white", edgecolor="C0",
            zorder=3, label="Fewer than 15 films")
plt.ylim(0)
plt.xlabel("Release year")
plt.ylabel("Median box office / budget")
plt.legend()
save("q3_line", "Median returns were mostly higher in the 2010s than the 2000s")

# Q3: median budget by year
plt.figure(figsize=(10, 6))
plt.plot(q3.year, q3.median_budget_usd / 1e6, marker="o")
plt.scatter(few.year, few.median_budget_usd / 1e6, color="white",
            edgecolor="C0", zorder=3, label="Fewer than 15 films")
plt.ylim(0)
plt.xlabel("Release year")
plt.ylabel("Median budget (million USD, not inflation-adjusted)")
plt.legend()
save("q3_budget", "Median budgets were mostly higher in the 2010s than the 2000s")