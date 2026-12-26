# Exercise 7: Log of tests with tools
Project: Do bigger film budgets pay off? Data: Wikidata (CC0 1.0)

| Date | Tool (version) | What I tried | Result | Kept or dropped, and why |
|---|---|---|---|---|
| 25 Dec 2026 | matplotlib 3.11.0 | Q1 scatter, log scales | 3-chart-data/q1_scatter.png | Kept: shows all films and the spread |
| 25 Dec 2026 | matplotlib 3.11.0 | Q3 line, median return by year | 3-chart-data/q3_line.png | Kept: marks years with few films |
| 26 Dec 2026 | matplotlib 3.11.0 | Q3 line, median budget by year | 3-chart-data/q3_budget.png | Kept: answers the budget part of Q3 |
| 25 Dec 2026 | Plotly 6.7.0, kaleido 1.5.2 | Q2 horizontal bars by genre | 3-chart-data/q2_genres.png | Kept: long genre names are easy to read |
| 25 Dec 2026 | Plotly 6.7.0, kaleido 1.5.2 | Q4 bars, follow-ups vs others | 3-chart-data/q4_sequels.png | Kept: direct comparison |

## Use of AI
Claude wrote the chart code. I ran it and checked the numbers: 557 films; follow-ups 4.06, others 2.46.