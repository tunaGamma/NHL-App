from dash import html, dcc, dash
import dash_bootstrap_components as dbc

app = dash.Dash(__name__)

app.layout = dbc.Container(children = [
    html.H1("Title NHL"),
])