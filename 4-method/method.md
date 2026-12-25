# Method

## Research questions
- Q1: Do films with bigger budgets earn more box office revenue for each dollar spent?
- Q2: Which genres earn the most compared with their budget?
- Q3: How have film budgets and returns changed from 2000 to 2025?
- Q4: Do sequels earn a better return than original films?

## Source
Wikidata (https://www.wikidata.org), CC0 1.0. Retrieved with 1-raw-data/films_query.sparql on 24 December 2026.

## Choices and limits
- Only films with budget and box office in US dollars.
- Coverage is not complete: films with missing values are not included.
- "Sequel" is approximated by "follows another film".

## Tools
Python (pandas) for cleaning and analysis. matplotlib (Q1, Q3) and Plotly (Q2, Q4) for charts.

## Method choices
- Median instead of mean, because of extreme returns.
- Genres with at least 30 films; a film can count in several.
- Values are not adjusted for inflation.

## Data acquisition
Downloaded as CSV from the Wikidata Query Service with 1-raw-data/films_query.sparql, drafted with AI (Claude). The raw file is unchanged.