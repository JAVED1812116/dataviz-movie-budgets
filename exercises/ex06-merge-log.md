# Exercise 6: Merge log

## Datasets and key
| Dataset | File | Licence |
|---|---|---|
| Films | 2-transformations/films_clean.csv (557 rows) | CC0 1.0 |
| US consumer price index (World Bank, FP.CPI.TOTL) | 1-raw-data/us_cpi.csv | CC BY 4.0 |

Key: release year. Left join, so no film is lost.
Code: 2-transformations/merge.py

## Counts
| Check | Result |
|---|---|
| Films before | 557 |
| Rows after merge | 557 |
| Films without CPI | 4 (no CPI value for their year) |

## Result
New file: 2-transformations/films_merged.csv
New column: budget_adjusted_usd, in 2024 dollars = budget x CPI 2024 / CPI of release year.

## Limits
US inflation is used for all films, also films made outside the US.

## Use of AI
Claude wrote the merge code and drafted this log.