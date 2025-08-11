import dash
from dash import html, dcc, callback, Output, Input, State
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
from database import fetch_health_sanitation_data

dash.register_page(__name__, path="/health-sanitation",
                   name="Health & Sanitation")

layout = dbc.Container([
    # Header with filters
    dbc.Row([
        dbc.Col([
            html.H2("Health & Sanitation Department Dashboard"),
            html.P("Sanitation, health camps, and waste management analytics",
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
                                id='health-date-range',
                                start_date=datetime.now() - timedelta(days=30),
                                end_date=datetime.now(),
                                display_format='DD/MM/YYYY'
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Zone:"),
                            # TODO: Customize zone options according to your city's health and sanitation zones
                            dcc.Dropdown(
                                id='health-zone-filter',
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
                            html.Label("Service Type:"),
                            # TODO: Customize service types according to your health department's offerings
                            dcc.Dropdown(
                                id='health-service-filter',
                                options=[
                                    {'label': 'All Services', 'value': 'all'},
                                    {'label': 'Waste Collection', 'value': 'waste'},
                                    {'label': 'Health Camps', 'value': 'camps'},
                                    {'label': 'Sanitation', 'value': 'sanitation'},
                                    {'label': 'Disease Control', 'value': 'disease'},
                                    {'label': 'Water Quality', 'value': 'water'}
                                    # TODO: Add or modify service types based on your department's activities
                                ],
                                value='all',
                                clearable=False
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Actions:"),
                            html.Br(),
                            dbc.Button(
                                "📊 Export Data", id="health-export-btn", color="success", size="sm"),
                            html.Br(),
                            dbc.Button("📈 Detailed Report", id="health-report-btn",
                                       color="info", size="sm", className="mt-1")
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
                html.H5("Sanitation Score", className="card-title"),
                html.H3(id="sanitation-score", className="card-text"),
                html.P(id="sanitation-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Health Camps", className="card-title"),
                html.H3(id="health-camps", className="card-text"),
                html.P(id="camps-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Active Staff", className="card-title"),
                html.H3(id="active-staff", className="card-text"),
                html.P(id="staff-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Waste Collected", className="card-title"),
                html.H3(id="waste-collected", className="card-text"),
                html.P(id="waste-change", className="text-muted")
            ])
        ]), md=3),
    ], className="mb-4"),

    # Charts Row 1
    dbc.Row([
        dbc.Col([
            html.H5("Waste Collection by Zone"),
            dcc.Graph(id="waste-collection-chart", style={"height": "300px"})
        ], md=6),
        dbc.Col([
            html.H5("Monthly Health Camp Participation"),
            dcc.Graph(id="health-camp-chart", style={"height": "300px"})
        ], md=6),
    ], className="mb-4"),

    # Charts Row 2
    dbc.Row([
        dbc.Col([
            html.H5("Sanitation Score Trends"),
            dcc.Graph(id="sanitation-trends-chart", style={"height": "300px"})
        ], md=6),
        dbc.Col([
            html.H5("Service Performance by Type"),
            dcc.Graph(id="service-performance-chart",
                      style={"height": "300px"})
        ], md=6),
    ]),



    # Modal for detailed reports
    dbc.Modal([
        dbc.ModalHeader(dbc.ModalTitle(id="health-modal-title")),
        dbc.ModalBody(id="health-modal-content"),
        dbc.ModalFooter(
            dbc.Button("Close", id="close-health-modal", className="ms-auto")
        ),
    ], id="health-detail-modal", size="xl"),

], fluid=True)

# Callbacks for interactive features


@callback(
    [Output("sanitation-score", "children"),
     Output("sanitation-change", "children"),
     Output("health-camps", "children"),
     Output("camps-change", "children"),
     Output("active-staff", "children"),
     Output("staff-change", "children"),
     Output("waste-collected", "children"),
     Output("waste-change", "children")],
    [Input("health-date-range", "start_date"),
     Input("health-date-range", "end_date"),
     Input("health-zone-filter", "value"),
     Input("health-service-filter", "value")],
    prevent_initial_call=True
)
def update_health_metrics(start_date, end_date, zone, service_type):
    """Update health & sanitation metrics based on filters"""
    # TODO: Replace these placeholder values with actual data from your health and sanitation system
    # Generate realistic health & sanitation metrics
    sanitation_score = "88%"  # TODO: Update with actual sanitation assessment scores
    sanitation_change = "↑ 5.2% vs last month"  # TODO: Calculate actual changes in sanitation scores
    health_camps = "15"  # TODO: Update with actual number of health camps
    camps_change = "3 camps completed this month"  # TODO: Update with actual health camp statistics
    active_staff = "210"  # TODO: Update with actual staff count
    staff_change = "↑ 8.5% vs last quarter"  # TODO: Calculate actual staff changes
    waste_collected = "1,200 Tons"  # TODO: Update with actual waste collection data
    waste_change = "↑ 12.3% vs last month"  # TODO: Calculate actual changes in waste collection

    return sanitation_score, sanitation_change, health_camps, camps_change, active_staff, staff_change, waste_collected, waste_change


@callback(
    Output("waste-collection-chart", "figure"),
    [Input("health-date-range", "start_date"),
     Input("health-date-range", "end_date"),
     Input("health-service-filter", "value")],
    prevent_initial_call=True
)
def update_waste_collection_chart(start_date, end_date, service_type):
    """Update waste collection chart"""
    # TODO: Replace these placeholder values with actual waste collection data from your system
    # Generate realistic waste collection data
    # TODO: Implement actual waste collection data retrieval and processing logic
    zones = ['Zone 1', 'Zone 2', 'Zone 3', 'Zone 4', 'Zone 5', 'Zone 6', 'Zone 7', 'Zone 8', 'Zone 9', 'Zone 10', 'Zone 11', 'Zone 12', 'Zone 13', 'Zone 14', 'Zone 15']
    waste_amounts = [400, 350, 450, 380, 420, 390, 410, 370, 430, 360, 440, 400, 380, 420, 390]

    fig = go.Figure(go.Bar(
        x=zones,
        y=waste_amounts,
        marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    ))
    fig.update_layout(
        title="Waste Collection by Zone",
        xaxis_title="Zones",
        yaxis_title="Waste Collected (Tons)",
        height=300
    )
    return fig


@callback(
    Output("health-camp-chart", "figure"),
    [Input("health-date-range", "start_date"),
     Input("health-date-range", "end_date"),
     Input("health-zone-filter", "value")],
    prevent_initial_call=True
)
def update_health_camp_chart(start_date, end_date, zone):
    """Update health camp participation chart"""
    # Generate realistic health camp data
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    participation = [120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340]

    fig = go.Figure(go.Scatter(
        x=months,
        y=participation,
        mode='lines+markers',
        name='Participation',
        line=dict(color='#4ECDC4', width=3),
        marker=dict(size=8)
    ))
    fig.update_layout(
        title="Monthly Health Camp Participation",
        xaxis_title="Month",
        yaxis_title="Number of Participants",
        height=300,
        hovermode='x unified'
    )
    return fig


@callback(
    Output("sanitation-trends-chart", "figure"),
    [Input("health-date-range", "start_date"),
     Input("health-date-range", "end_date"),
     Input("health-zone-filter", "value")],
    prevent_initial_call=True
)
def update_sanitation_trends_chart(start_date, end_date, zone):
    """Update sanitation trends chart"""
    # Generate realistic sanitation trends data
    days = list(range(1, 31))
    sanitation_scores = [82, 84, 83, 85, 86, 85, 87, 86, 88, 87, 89, 88, 90,
                         89, 91, 90, 92, 91, 93, 92, 94, 93, 95, 94, 96, 95, 97, 96, 98, 97]

    fig = go.Figure(go.Scatter(
        x=days,
        y=sanitation_scores,
        mode='lines+markers',
        name='Sanitation Score',
        line=dict(color='#FF6B6B', width=2),
        marker=dict(size=4)
    ))
    fig.update_layout(
        title="Daily Sanitation Score Trend",
        xaxis_title="Day",
        yaxis_title="Sanitation Score (%)",
        height=300
    )
    return fig


@callback(
    Output("service-performance-chart", "figure"),
    [Input("health-date-range", "start_date"),
     Input("health-date-range", "end_date"),
     Input("health-zone-filter", "value")],
    prevent_initial_call=True
)
def update_service_performance_chart(start_date, end_date, zone):
    """Update service performance chart"""
    services = ['Waste Collection', 'Health Camps',
                'Sanitation', 'Disease Control', 'Water Quality']
    performance_scores = [92, 88, 85, 90, 87]

    fig = go.Figure(go.Bar(
        x=services,
        y=performance_scores,
        marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    ))
    fig.update_layout(
        title="Service Performance by Type",
        xaxis_title="Service Type",
        yaxis_title="Performance Score (%)",
        height=300
    )
    return fig

# Tab content callbacks










# Modal callbacks


@callback(
    [Output("health-detail-modal", "is_open"),
     Output("health-modal-title", "children"),
     Output("health-modal-content", "children")],
    [Input("health-export-btn", "n_clicks"),
     Input("health-report-btn", "n_clicks"),
     Input("close-health-modal", "n_clicks")],
    [State("health-detail-modal", "is_open")],
    prevent_initial_call=True
)
def toggle_health_modal(export_clicks, report_clicks, close_clicks, is_open):
    """Handle health modal opening/closing"""
    ctx = dash.callback_context
    if not ctx.triggered:
        return is_open, "", ""

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]

    if button_id == "close-health-modal":
        return False, "", ""

    elif button_id == "health-export-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Export Options"),
                html.P("Select the data you want to export:"),
                dbc.Checklist(
                    options=[
                        {"label": "Waste Management", "value": "waste"},
                        {"label": "Health Camps", "value": "camps"},
                        {"label": "Sanitation Data", "value": "sanitation"},
                        {"label": "Service Performance", "value": "performance"},
                        {"label": "Staff Reports", "value": "staff"}
                    ],
                    value=["waste"],
                    id="health-export-options"
                ),
                html.Br(),
                dbc.Button("📥 Download Excel",
                           color="success", className="me-2"),
                dbc.Button("📄 Download PDF", color="danger")
            ])
        ])
        return True, "Export Health & Sanitation Data", content

    elif button_id == "health-report-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Health & Sanitation Department Report"),
                html.P(
                    "Comprehensive analysis of sanitation, health camps, and waste management."),
                html.Hr(),
                html.H6("Executive Summary"),
                html.Ul([
                    html.Li("Sanitation score: 88% (↑ 5.2% vs last month)"),
                    html.Li("Health camps: 15 (3 camps completed this month)"),
                    html.Li("Active staff: 210 (↑ 8.5% vs last quarter)"),
                    html.Li("Waste collected: 1,200 Tons (↑ 12.3% vs last month)")
                ]),
                html.Hr(),
                html.H6("Key Insights"),
                html.Ul([
                    html.Li("Waste collection efficiency improving"),
                    html.Li("Health camp participation increasing"),
                    html.Li("Sanitation scores showing positive trend"),
                    html.Li("Staff productivity at optimal levels")
                ])
            ])
        ])
        return True, "Health & Sanitation Detailed Report", content

    return is_open, "", ""
