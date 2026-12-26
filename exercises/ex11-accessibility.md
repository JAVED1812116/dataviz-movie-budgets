# Exercise 11: Accessibility check

## Contrast (WCAG 2.x, on white)
| Charts | Element | Colour | Ratio | Needed | Result |
|---|---|---|---|---|---|
| Q1, before | dots, 50% opacity | #1F77B4 | about 2.0:1 | 3:1 | fail |
| Q1, after | solid dots | #1F77B4 | 4.8:1 | 3:1 | pass |
| Q3 (both) | line and points | #1F77B4 | 4.8:1 | 3:1 | pass |
| Q2, Q4 | bars | #636EFA | 4.1:1 | 3:1 | pass |

## Colour-blind safety
Each chart uses one data colour, so no comparison depends on telling colours apart. In Q3, years with fewer than 15 films are hollow points (shape, not colour).

## Alternative text
- Q1: Scatter plot of budget and return for 557 films, both on log scales. Returns vary widely at every budget; there is almost no relationship (rank correlation 0.03).
- Q2: Bar chart of median return by genre. Teen 4.70 and romance 4.21 are highest; drama 2.65 and science fiction 2.46 are lowest.
- Q3 returns: Line chart, 2000-2025. Median returns were 1.8 to 3.2 in 2000-2009 and 2.8 to 4.4 in 2010-2019. The lowest is 0.70 in 2020 (9 films).
- Q3 budgets: Line chart, 2000-2024, median budget in 2024 US dollars. The values rise and fall from year to year with no steady trend: the lowest is about 29 million (2021), the highest about 116 million (2024, fewer than 15 films).
- Q4: Bar chart. Films that follow another film: median return 4.06. Other films: 2.46.

## What I changed
Q1: removed the transparency so the dots reach 3:1. Overlapping dots are now harder to tell apart.

## Use of AI
Claude calculated the contrast ratios and drafted the alt texts.