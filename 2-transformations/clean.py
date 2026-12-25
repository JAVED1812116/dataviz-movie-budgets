import pandas as pd

raw = pd.read_csv("1-raw-data/films_raw.csv")
d = raw[raw.box_office_worldwide_usd > 0]
n_world = len(d)
d = d[(d.budget_usd >= 100000) & (d.box_office_worldwide_usd >= 100000)].copy()
d["return_ratio"] = d.box_office_worldwide_usd / d.budget_usd
d["check_manually"] = d.return_ratio > 50
d.to_csv("2-transformations/films_clean.csv", index=False)

print("Raw:", len(raw), "Worldwide:", n_world, "Clean:", len(d))
print(d[d.check_manually][["title", "year", "budget_usd", "box_office_worldwide_usd"]])