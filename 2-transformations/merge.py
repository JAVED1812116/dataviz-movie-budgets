import pandas as pd

films = pd.read_csv("2-transformations/films_clean.csv")
cpi = pd.read_csv("1-raw-data/us_cpi.csv", skiprows=4)
usa = cpi[cpi["Country Code"] == "USA"]

years = [c for c in usa.columns if c.isdigit()]
usa = usa[years].T.reset_index().dropna()
usa.columns = ["year", "cpi"]
usa["year"] = usa.year.astype(int)

m = films.merge(usa, on="year", how="left")
base = int(usa.year.max())
base_cpi = usa.loc[usa.year == base, "cpi"].iloc[0]
m["budget_adjusted_usd"] = m.budget_usd * base_cpi / m.cpi
m.to_csv("2-transformations/films_merged.csv", index=False)

print("Films:", len(films), "After merge:", len(m))
print("Without CPI:", m.cpi.isna().sum())
print("Base year:", base)