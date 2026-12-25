import pandas as pd
import plotly.express as px

def save(fig, name, notes):
    fig.update_traces(texttemplate="%{value:.2f}×", textposition="outside")
    fig.add_annotation(text=notes, xref="paper", yref="paper",
                       x=0, y=-0.18, showarrow=False, xanchor="left")
    fig.update_layout(template="plotly_white",
                      margin=dict(l=140, r=60, t=70, b=110))
    fig.write_image(f"3-chart-data/{name}.png", width=1000, height=650, scale=2)

source = "Source: Wikidata. Data licence: CC0 1.0. Tool: Plotly."

# Q2: genres
q2 = pd.read_csv("3-chart-data/q2.csv")
fig = px.bar(q2, x="median_return", y="genre", orientation="h",
             title="Teen and romance films had the highest median returns",
             labels={"median_return": "Median box office / budget", "genre": ""})
fig.update_yaxes(autorange="reversed")
save(fig, "q2_genres",
     "Genres with 30+ films; a film can count in several.<br>" + source)

# Q4: sequels
q4 = pd.read_csv("3-chart-data/q4.csv")
fig = px.bar(q4, x="follows_another_film", y="median_return",
             title="Films that follow another film had higher median returns",
             labels={"median_return": "Median box office / budget",
                     "follows_another_film": ""})
save(fig, "q4_sequels",
     "439 other films, 118 follow-ups.<br>" + source)