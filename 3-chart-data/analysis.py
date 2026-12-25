import pandas as pd

d = pd.read_csv("2-transformations/films_clean.csv")

def summary(t, key):
    return t.groupby(key).agg(
        films=("film", "count"),
        median_budget_usd=("budget_usd", "median"),
        median_return=("return_ratio", "median")).round(2)

# Q1: one row per film
d[["title", "year", "budget_usd", "return_ratio"]].to_csv("3-chart-data/q1.csv", index=False)

# Q2: a film counts in each of its genres; genres with 30+ films
g = d.assign(genre=d.genres.str.split("|")).explode("genre")
q2 = summary(g, "genre")
q2 = q2[q2.films >= 30].sort_values("median_return", ascending=False)
q2.to_csv("3-chart-data/q2.csv")

# Q3: by year
summary(d, "year").to_csv("3-chart-data/q3.csv")

# Q4: sequel proxy
q4 = summary(d, "follows_another_film")
q4 = q4.rename(index={0: "Other films", 1: "Follows another film"})
q4.to_csv("3-chart-data/q4.csv")

print(q2.head(3))
print(q4)