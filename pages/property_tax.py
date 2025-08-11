import dash
from dash import html, dcc, callback, Output, Input, State
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
from database import fetch_property_tax_data

dash.register_page(__name__, path="/property-tax", name="Property Tax")

layout = dbc.Container([
    # Header with filters
    dbc.Row([
        dbc.Col([
            html.H2("Property Tax Department Dashboard"),
            html.P("Revenue, assessment, and collection analytics",
                   className="text-muted")
        ])
    ]),

    # Interactive Filters
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("🔍 Filters & Controls", className="card-title"),
                    dbc.Row([
                        dbc.Col([
                            html.Label("Date Range:"),
                            dcc.DatePickerRange(
                                id='tax-date-range',
                                start_date=datetime.now() - timedelta(days=30),
                                end_date=datetime.now(),
                                display_format='DD/MM/YYYY'
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Zone:"),
                            # TODO: Customize zone options according to your city's zoning structure
                            dcc.Dropdown(
                                id='tax-zone-filter',
                                options=[
                                    {'label': 'All Zones', 'value': 'all'},
                                    {'label': 'Zone A - Central', 'value': 'zone_a'},
                                    {'label': 'Zone B - North', 'value': 'zone_b'},
                                    {'label': 'Zone C - South', 'value': 'zone_c'},
                                    {'label': 'Zone D - East', 'value': 'zone_d'},
                                    {'label': 'Zone E - West', 'value': 'zone_e'}
                                    # TODO: Add or modify zones based on your municipal corporation's structure
                                ],
                                value='all',
                                clearable=False
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Payment Mode:"),
                            # TODO: Customize payment modes according to your tax collection system
                            dcc.Dropdown(
                                id='tax-payment-filter',
                                options=[
                                    {'label': 'All Modes', 'value': 'all'},
                                    {'label': 'Cash', 'value': 'cash'},
                                    {'label': 'Online', 'value': 'online'},
                                    {'label': 'Cheque', 'value': 'cheque'},
                                    {'label': 'Card', 'value': 'card'}
                                    # TODO: Add or modify payment modes based on available options
                                ],
                                value='all',
                                clearable=False
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Actions:"),
                            html.Br(),
                            dbc.Button(
                                "📊 Export Data", id="tax-export-btn", color="success", size="sm"),
                            html.Br(),
                                                         dbc.Button("📈 Detailed Report", id="tax-report-btn", color="info", size="sm", className="mt-1")
                        ], md=3)
                    ])
                ])
            ], className="mb-4")
        ])
    ]),

    # Key Metrics Cards
    dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Today's Collection", className="card-title"),
                html.H3(id="today-collection", className="card-text"),
                html.P(id="today-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Total Collection", className="card-title"),
                html.H3(id="total-collection", className="card-text"),
                html.P(id="total-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Target Collection", className="card-title"),
                html.H3(id="target-collection", className="card-text"),
                html.P(id="target-status", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Target Achievement", className="card-title"),
                html.H3(id="achievement-percentage", className="card-text"),
                html.P(id="achievement-status", className="text-muted")
            ])
        ]), md=3),
    ], className="mb-4"),

    # Charts Row 1
    dbc.Row([
        dbc.Col([
            html.H5("Collection by Payment Mode (In Lac)"),
            dcc.Graph(id="payment-mode-chart", style={"height": "300px"})
        ], md=4),
        dbc.Col([
            html.H5("Collection by Usage Type (In Lac)"),
            dcc.Graph(id="usage-type-chart", style={"height": "300px"})
        ], md=4),
        dbc.Col([
            html.H5("Zone-wise Collection"),
            dcc.Graph(id="zone-collection-chart", style={"height": "300px"})
        ], md=4),
    ], className="mb-4"),

    # Charts Row 2
    dbc.Row([
        dbc.Col([
            html.H5("Total Cumulative Collection (In Lac)"),
            dcc.Graph(id="cumulative-chart", style={"height": "300px"})
        ], md=8),
        dbc.Col([
            html.H5("Collection Trends"),
            dcc.Graph(id="trends-chart", style={"height": "300px"})
        ], md=4),
    ]),



    # Modal for detailed reports
    dbc.Modal([
        dbc.ModalHeader(dbc.ModalTitle(id="tax-modal-title")),
        dbc.ModalBody(id="tax-modal-content"),
        dbc.ModalFooter(
            dbc.Button("Close", id="close-tax-modal", className="ms-auto")
        ),
    ], id="tax-detail-modal", size="xl"),

], fluid=True)

# Callbacks for interactive features


@callback(
    [Output("today-collection", "children"),
     Output("today-change", "children"),
     Output("total-collection", "children"),
     Output("total-change", "children"),
     Output("target-collection", "children"),
     Output("target-status", "children"),
     Output("achievement-percentage", "children"),
     Output("achievement-status", "children")],
    [Input("tax-date-range", "start_date"),
     Input("tax-date-range", "end_date"),
     Input("tax-zone-filter", "value"),
     Input("tax-payment-filter", "value")],
    prevent_initial_call=True
)
def update_tax_metrics(start_date, end_date, zone, payment_mode):
    """Update property tax metrics based on filters"""
    # TODO: Replace these placeholder values with actual data from your tax collection system
    # Generate realistic property tax metrics
    today_collection = "₹110.27 Lac"  # TODO: Update with actual daily collection
    today_change = "↑ 12.5% vs yesterday"  # TODO: Calculate actual daily change
    total_collection = "₹13,535.38 Lac"  # TODO: Update with actual total collection
    total_change = "↑ 8.2% vs last month"  # TODO: Calculate actual monthly change
    target_collection = "₹15,000.00 Lac"  # TODO: Set your actual annual target
    target_status = "90.3% of annual target"  # TODO: Calculate actual progress
    achievement_percentage = "90.3%"  # TODO: Calculate actual achievement percentage
    achievement_status = "On track to exceed target"  # TODO: Update status based on actual performance

    return today_collection, today_change, total_collection, total_change, target_collection, target_status, achievement_percentage, achievement_status


@callback(
    Output("payment-mode-chart", "figure"),
    [Input("tax-date-range", "start_date"),
     Input("tax-date-range", "end_date"),
     Input("tax-zone-filter", "value")],
    prevent_initial_call=True
)
def update_payment_mode_chart(start_date, end_date, zone):
    """Update payment mode chart"""
    # Generate realistic payment mode data
    fig = go.Figure(go.Pie(
        labels=['CASH', 'ONLINE', 'CHEQUE', 'CARD'],
        values=[3000, 5000, 2000, 1000],
        hole=0.4,
        marker_colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    ))
    fig.update_layout(
        title="Collection by Payment Mode",
        height=300,
        showlegend=True
    )
    return fig


@callback(
    Output("usage-type-chart", "figure"),
    [Input("tax-date-range", "start_date"),
     Input("tax-date-range", "end_date"),
     Input("tax-zone-filter", "value")],
    prevent_initial_call=True
)
def update_usage_type_chart(start_date, end_date, zone):
    """Update usage type chart"""
    # Generate realistic usage type data
    fig = go.Figure(go.Pie(
        labels=['RESIDENTIAL', 'COMMERCIAL', 'INDUSTRIAL', 'INSTITUTIONAL'],
        values=[7000, 3000, 2000, 1000],
        hole=0.4,
        marker_colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    ))
    fig.update_layout(
        title="Collection by Usage Type",
        height=300,
        showlegend=True
    )
    return fig


@callback(
    Output("zone-collection-chart", "figure"),
    [Input("tax-date-range", "start_date"),
     Input("tax-date-range", "end_date"),
     Input("tax-payment-filter", "value")],
    prevent_initial_call=True
)
def update_zone_collection_chart(start_date, end_date, payment_mode):
    """Update zone collection chart"""
    # Generate realistic zone collection data
    zones = ['Zone 1', 'Zone 2', 'Zone 3', 'Zone 4', 'Zone 5', 'Zone 6', 'Zone 7', 'Zone 8', 'Zone 9', 'Zone 10', 'Zone 11', 'Zone 12', 'Zone 13', 'Zone 14', 'Zone 15']
    collections = [2800, 3200, 2400, 2600, 2500, 2900, 3100, 2700, 3300, 2400, 2800, 3000, 2600, 3200, 2900]

    fig = go.Figure(go.Bar(
        x=zones,
        y=collections,
        marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    ))
    fig.update_layout(
        title="Zone-wise Collection",
        xaxis_title="Zones",
        yaxis_title="Collection (Lac)",
        height=300
    )
    return fig


@callback(
    Output("cumulative-chart", "figure"),
    [Input("tax-date-range", "start_date"),
     Input("tax-date-range", "end_date"),
     Input("tax-zone-filter", "value")],
    prevent_initial_call=True
)
def update_cumulative_chart(start_date, end_date, zone):
    """Update cumulative collection chart"""
    months = ['Apr-2024', 'May-2024', 'Jun-2024', 'Jul-2024', 'Aug-2024', 'Sep-2024',
              'Oct-2024', 'Nov-2024', 'Dec-2024', 'Jan-2025', 'Feb-2025', 'Mar-2025']
    cumulative_values = [1000, 2000, 3000, 4000, 5000,
                         6000, 7000, 9000, 10000, 11000, 12000, 13500]

    fig = go.Figure(go.Scatter(
        x=months,
        y=cumulative_values,
        mode='lines+markers',
        name='Cumulative Collection',
        line=dict(color='#4ECDC4', width=3),
        marker=dict(size=8)
    ))
    fig.update_layout(
        title="Total Cumulative Collection",
        xaxis_title="Month",
        yaxis_title="Collection (Lac)",
        height=300,
        hovermode='x unified'
    )
    return fig


@callback(
    Output("trends-chart", "figure"),
    [Input("tax-date-range", "start_date"),
     Input("tax-date-range", "end_date"),
     Input("tax-payment-filter", "value")],
    prevent_initial_call=True
)
def update_trends_chart(start_date, end_date, payment_mode):
    """Update collection trends chart"""
    days = list(range(1, 31))
    daily_collections = [85, 92, 88, 95, 102, 98, 105, 112, 108, 115, 122, 118, 125, 132,
                         128, 135, 142, 138, 145, 152, 148, 155, 162, 158, 165, 172, 168, 175, 182, 178]

    fig = go.Figure(go.Scatter(
        x=days,
        y=daily_collections,
        mode='lines+markers',
        name='Daily Collection',
        line=dict(color='#FF6B6B', width=2),
        marker=dict(size=4)
    ))
    fig.update_layout(
        title="Daily Collection Trends",
        xaxis_title="Day",
        yaxis_title="Collection (Lac)",
        height=300
    )
    return fig

# Tab content callbacks







# Modal callbacks


@callback(
    [Output("tax-detail-modal", "is_open"),
     Output("tax-modal-title", "children"),
     Output("tax-modal-content", "children")],
    [Input("tax-export-btn", "n_clicks"),
     Input("tax-report-btn", "n_clicks"),
     Input("close-tax-modal", "n_clicks")],
    [State("tax-detail-modal", "is_open")],
    prevent_initial_call=True
)
def toggle_tax_modal(export_clicks, report_clicks, close_clicks, is_open):
    """Handle tax modal opening/closing"""
    ctx = dash.callback_context
    if not ctx.triggered:
        return is_open, "", ""

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]

    if button_id == "close-tax-modal":
        return False, "", ""

    elif button_id == "tax-export-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Export Options"),
                html.P("Select the data you want to export:"),
                dbc.Checklist(
                    options=[
                        {"label": "Collection Summary", "value": "collection"},
                        {"label": "Assessment Data", "value": "assessment"},
                        {"label": "Payment Analysis", "value": "payment"},
                        {"label": "Zone-wise Data", "value": "zone"},
                        {"label": "Recovery Reports", "value": "recovery"}
                    ],
                    value=["collection"],
                    id="tax-export-options"
                ),
                html.Br(),
                dbc.Button("📥 Download Excel",
                           color="success", className="me-2"),
                dbc.Button("📄 Download PDF", color="danger")
            ])
        ])
        return True, "Export Property Tax Data", content

    elif button_id == "tax-report-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Property Tax Department Report"),
                html.P(
                    "Comprehensive analysis of revenue, assessment, and collection analytics."),
                html.Hr(),
                html.H6("Executive Summary"),
                html.Ul([
                    html.Li(
                        "Today's collection: ₹110.27 Lac (↑ 12.5% vs yesterday)"),
                    html.Li(
                        "Total collection: ₹13,535.38 Lac (↑ 8.2% vs last month)"),
                    html.Li(
                        "Target achievement: 90.3% (on track to exceed target)"),
                    html.Li("Online payment adoption: 72% (↑ 7% vs last year)")
                ]),
                html.Hr(),
                html.H6("Key Insights"),
                html.Ul([
                    html.Li("Collection showing strong upward trend"),
                    html.Li("Online payment adoption increasing"),
                    html.Li("Zone-wise performance balanced"),
                    html.Li("Recovery rate exceeding targets")
                ])
            ])
        ])
        return True, "Property Tax Detailed Report", content

    return is_open, "", ""
