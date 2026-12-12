import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output, callback

df = pd.read_csv("data/london_houses.csv", encoding="latin1")

app = Dash(__name__)

app.layout = html.Div(
    [
        html.H2("London Houses Dashboard"),
        dcc.Dropdown(
            id="neighborhood",
            options=[{"label": "All neighborhoods", "value": "All"}]
            + [{"label": n, "value": n} for n in sorted(df["Neighborhood"].unique())],
            value="All",
            clearable=False,
            style={"width": "320px"},
        ),
        dcc.Graph(id="scatter"),
    ],
    style={"fontFamily": "sans-serif", "margin": "24px"},
)


@callback(Output("scatter", "figure"), Input("neighborhood", "value"))
def update_chart(neighborhood):
    data = df if neighborhood == "All" else df[df["Neighborhood"] == neighborhood]
    fig = px.scatter(
        data,
        x="Square Meters",
        y="Price (£)",
        color="Property Type",
        hover_name="Address",
        title=f"Size vs. Price - {neighborhood}",
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True)
