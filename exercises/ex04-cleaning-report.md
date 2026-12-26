# Exercise 4: Cleaning report
Question: Do bigger film budgets pay off?
Data: Wikidata (CC0 1.0), films_raw.csv, 1,462 rows.

## Problems and decisions
| Problem | What I did | Rows after |
|---|---|---|
| Many films have no worldwide box office value | Kept only films with a worldwide value | 560 |
| Some values are under 100,000 USD (possible errors) | Removed these films | 557 |
| Very high returns (above 50) | Flagged 2 films and kept them | 557 |

## Before and after
Rows: 1,462 before, 557 after. New columns: return_ratio, check_manually.
The raw file is unchanged. Code: 2-transformations/clean.py

## Limits
- Films with missing values are not included.
- Values are not adjusted for inflation.
- Only a few films from 2020, 2023, 2024 and 2025.
- The 2 flagged films: My Big Fat Greek Wedding, Get Out.

## Use of AI
Claude wrote the cleaning code and drafted this report.