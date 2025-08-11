import dash
from dash import html, dcc, page_container
import dash_bootstrap_components as dbc

app = dash.Dash(__name__, use_pages=True,
                external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = dbc.Container([
    dcc.Location(id="url"),
    dbc.NavbarSimple(
        children=[
            dbc.NavItem(dcc.Link("Home", href="/", className="nav-link")),
            dbc.NavItem(dcc.Link("Property Tax",
                        href="/property-tax", className="nav-link")),
            dbc.NavItem(dcc.Link("Administration",
                        href="/administration", className="nav-link")),
            dbc.NavItem(
                dcc.Link("Engineering", href="/engineering", className="nav-link")),
            dbc.NavItem(dcc.Link("Health & Sanitation",
                        href="/health-sanitation", className="nav-link")),
        ],
        brand="Municipal Corp Dashboard",
        color="primary",
        dark=True,
        className="mb-4"
    ),
    page_container
], fluid=True)

if __name__ == "__main__":
    app.run(debug=True, port=8050)
