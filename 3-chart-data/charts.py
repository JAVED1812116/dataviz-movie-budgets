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
plt.scatter(q1.budget_usd, q1.return_ratio, s=12)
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

# Q3: median budget by year, adjusted for inflation
m = pd.read_csv("2-transformations/films_merged.csv").dropna(subset=["cpi"])
adj = m.groupby("year").agg(films=("film", "count"),
                            budget=("budget_adjusted_usd", "median")).reset_index()
adj.to_csv("3-chart-data/q3_adjusted.csv", index=False)
small = adj[adj.films < 15]

note = ("Sources: Wikidata (CC0 1.0); World Bank CPI (CC BY 4.0), own calculation. "
        "Tool: matplotlib.")
plt.figure(figsize=(10, 6))
plt.plot(adj.year, adj.budget / 1e6, marker="o")
plt.scatter(small.year, small.budget / 1e6, color="white", edgecolor="C0",
            zorder=3, label="Fewer than 15 films")
plt.ylim(0)
plt.xlabel("Release year")
plt.ylabel("Median budget (million 2024 USD)")
plt.legend()
save("q3_budget", "Adjusted for inflation, median budgets show no steady trend")