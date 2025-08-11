import dash
from dash import html, dcc, callback, Output, Input, State
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
from database import fetch_engineering_projects

dash.register_page(__name__, path="/engineering", name="Engineering")

layout = dbc.Container([
    # Header with filters
    dbc.Row([
        dbc.Col([
            html.H2("Engineering Department Dashboard"),
            html.P("Project status, budget, and efficiency analytics",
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
                                id='eng-date-range',
                                start_date=datetime.now() - timedelta(days=30),
                                end_date=datetime.now(),
                                display_format='DD/MM/YYYY'
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Project Type:"),
                            # TODO: Customize project types according to your engineering department's focus areas
                            dcc.Dropdown(
                                id='eng-project-filter',
                                options=[
                                    {'label': 'All Projects', 'value': 'all'},
                                    {'label': 'Road Construction', 'value': 'roads'},
                                    {'label': 'Water Supply', 'value': 'water'},
                                    {'label': 'Sewerage', 'value': 'sewerage'},
                                    {'label': 'Street Lighting', 'value': 'lighting'},
                                    {'label': 'Building Maintenance', 'value': 'maintenance'}
                                    # TODO: Add or modify project types based on your department's projects
                                ],
                                value='all',
                                clearable=False
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Project Status:"),
                            # TODO: Customize project status options according to your project management system
                            dcc.Dropdown(
                                id='eng-status-filter',
                                options=[
                                    {'label': 'All Status', 'value': 'all'},
                                    {'label': 'On Track', 'value': 'on_track'},
                                    {'label': 'Delayed', 'value': 'delayed'},
                                    {'label': 'Completed', 'value': 'completed'},
                                    {'label': 'Planning', 'value': 'planning'}
                                    # TODO: Add or modify status types based on your project tracking system
                                ],
                                value='all',
                                clearable=False
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Actions:"),
                            html.Br(),
                            dbc.Button(
                                "📊 Export Data", id="eng-export-btn", color="success", size="sm"),
                            html.Br(),
                            dbc.Button("📈 Detailed Report", id="eng-report-btn",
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
                html.H5("Ongoing Projects", className="card-title"),
                html.H3(id="ongoing-projects", className="card-text"),
                html.P(id="ongoing-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Completed Projects", className="card-title"),
                html.H3(id="completed-projects", className="card-text"),
                html.P(id="completed-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Budget Used", className="card-title"),
                html.H3(id="budget-used", className="card-text"),
                html.P(id="budget-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Project Efficiency", className="card-title"),
                html.H3(id="project-efficiency", className="card-text"),
                html.P(id="efficiency-change", className="text-muted")
            ])
        ]), md=3),
    ], className="mb-4"),

    # Charts Row 1
    dbc.Row([
        dbc.Col([
            html.H5("Project Status Distribution"),
            dcc.Graph(id="project-status-chart", style={"height": "300px"})
        ], md=6),
        dbc.Col([
            html.H5("Monthly Project Progress"),
            dcc.Graph(id="project-progress-chart", style={"height": "300px"})
        ], md=6),
    ], className="mb-4"),

    # Charts Row 2
    dbc.Row([
        dbc.Col([
            html.H5("Budget Utilization by Project Type"),
            dcc.Graph(id="budget-utilization-chart", style={"height": "300px"})
        ], md=6),
        dbc.Col([
            html.H5("Project Timeline Analysis"),
            dcc.Graph(id="timeline-analysis-chart", style={"height": "300px"})
        ], md=6),
    ]),



    # Modal for detailed reports
    dbc.Modal([
        dbc.ModalHeader(dbc.ModalTitle(id="eng-modal-title")),
        dbc.ModalBody(id="eng-modal-content"),
        dbc.ModalFooter(
            dbc.Button("Close", id="close-eng-modal", className="ms-auto")
        ),
    ], id="eng-detail-modal", size="xl"),

], fluid=True)

# Callbacks for interactive features


@callback(
    [Output("ongoing-projects", "children", allow_duplicate=True),
     Output("ongoing-change", "children", allow_duplicate=True),
     Output("completed-projects", "children", allow_duplicate=True),
     Output("completed-change", "children", allow_duplicate=True),
     Output("budget-used", "children", allow_duplicate=True),
     Output("budget-change", "children", allow_duplicate=True),
     Output("project-efficiency", "children", allow_duplicate=True),
     Output("efficiency-change", "children", allow_duplicate=True)],
    [Input("eng-date-range", "start_date"),
     Input("eng-date-range", "end_date"),
     Input("eng-project-filter", "value"),
     Input("eng-status-filter", "value")],
    prevent_initial_call=True
)
def update_eng_metrics(start_date, end_date, project_type, status):
    """Update engineering metrics based on filters"""
    # TODO: Replace these placeholder values with actual data from your project management system
    # Generate realistic engineering metrics
    ongoing_projects = "8"  # TODO: Update with actual number of ongoing projects
    ongoing_change = "2 new projects started"  # TODO: Calculate actual project changes
    completed_projects = "24"  # TODO: Update with actual number of completed projects
    completed_change = "↑ 15% vs last quarter"  # TODO: Calculate actual completion rate changes
    budget_used = "₹2,500 Lac"  # TODO: Update with actual budget utilization
    budget_change = "75% of allocated budget"  # TODO: Calculate actual budget utilization percentage
    project_efficiency = "76%"  # TODO: Update with actual project efficiency metrics
    efficiency_change = "↑ 8% vs last month"  # TODO: Calculate actual efficiency changes

    return ongoing_projects, ongoing_change, completed_projects, completed_change, budget_used, budget_change, project_efficiency, efficiency_change


@callback(
    Output("project-status-chart", "figure"),
    [Input("eng-date-range", "start_date"),
     Input("eng-date-range", "end_date"),
     Input("eng-project-filter", "value")],
    prevent_initial_call=True
)
def update_project_status_chart(start_date, end_date, project_type):
    """Update project status chart"""
    # TODO: Replace these placeholder values with actual project status data
    # Generate realistic project status data
    fig = go.Figure(go.Pie(
        # TODO: Update labels and values with actual project status distribution
        labels=['In Progress', 'Completed', 'On Hold', 'Planning'],
        values=[15, 8, 1, 1],  # TODO: Update with actual count of projects in each status
        hole=0.4,
        marker_colors=['#4ECDC4', '#45B7D1', '#FF6B6B', '#FFC107']
    ))
    fig.update_layout(
        title="Project Status Distribution",
        height=300,
        showlegend=True
    )
    return fig


@callback(
    Output("project-progress-chart", "figure"),
    [Input("eng-date-range", "start_date"),
     Input("eng-date-range", "end_date"),
     Input("eng-status-filter", "value")],
    prevent_initial_call=True
)
def update_project_progress_chart(start_date, end_date, status):
    """Update project progress chart"""
    # Generate realistic project progress data
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    progress_rates = [10, 20, 30, 40, 50, 60, 70, 80, 90, 85, 88, 92]

    fig = go.Figure(go.Scatter(
        x=months,
        y=progress_rates,
        mode='lines+markers',
        name='Progress Rate',
        line=dict(color='#4ECDC4', width=3),
        marker=dict(size=8)
    ))
    fig.update_layout(
        title="Monthly Project Progress",
        xaxis_title="Month",
        yaxis_title="Progress Rate (%)",
        height=300,
        hovermode='x unified'
    )
    return fig


@callback(
    Output("budget-utilization-chart", "figure", allow_duplicate=True),
    [Input("eng-date-range", "start_date"),
     Input("eng-date-range", "end_date"),
     Input("eng-project-filter", "value")],
    prevent_initial_call=True
)
def update_budget_utilization_chart(start_date, end_date, project_type):
    """Update budget utilization chart"""
    # Generate realistic budget allocation data
    project_types = ['Road Construction', 'Water Supply', 'Sewerage', 'Street Lighting', 'Building Maintenance']
    budget_allocations = [800, 600, 500, 300, 300]

    fig = go.Figure(go.Bar(
        x=project_types,
        y=budget_allocations,
        marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    ))
    fig.update_layout(
        title="Budget Allocation by Project Type",
        xaxis_title="Project Type",
        yaxis_title="Budget (Lac)",
        height=300
    )
    return fig


@callback(
    Output("timeline-analysis-chart", "figure"),
    [Input("eng-date-range", "start_date"),
     Input("eng-date-range", "end_date"),
     Input("eng-status-filter", "value")],
    prevent_initial_call=True
)
def update_timeline_analysis_chart(start_date, end_date, status):
    """Update timeline analysis chart"""
    days = list(range(1, 31))
    completion_rates = [5, 8, 12, 15, 18, 22, 25, 28, 32, 35, 38, 42, 45,
                        48, 52, 55, 58, 62, 65, 68, 72, 75, 78, 82, 85, 88, 92, 95, 98, 100]

    fig = go.Figure(go.Scatter(
        x=days,
        y=completion_rates,
        mode='lines+markers',
        name='Completion Rate',
        line=dict(color='#FF6B6B', width=2),
        marker=dict(size=4)
    ))
    fig.update_layout(
        title="Project Timeline Analysis",
        xaxis_title="Day",
        yaxis_title="Completion Rate (%)",
        height=300
    )
    return fig

# Tab content callbacks










# Modal callbacks


@callback(
    [Output("eng-detail-modal", "is_open"),
     Output("eng-modal-title", "children"),
     Output("eng-modal-content", "children")],
    [Input("eng-export-btn", "n_clicks"),
     Input("eng-report-btn", "n_clicks"),
     Input("close-eng-modal", "n_clicks")],
    [State("eng-detail-modal", "is_open")],
    prevent_initial_call=True
)
def toggle_eng_modal(export_clicks, report_clicks, close_clicks, is_open):
    """Handle engineering modal opening/closing"""
    ctx = dash.callback_context
    if not ctx.triggered:
        return is_open, "", ""

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]

    if button_id == "close-eng-modal":
        return False, "", ""

    elif button_id == "eng-export-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Export Options"),
                html.P("Select the data you want to export:"),
                dbc.Checklist(
                    options=[
                        {"label": "Project Summary", "value": "projects"},
                        {"label": "Budget Analysis", "value": "budget"},
                        {"label": "Performance Metrics", "value": "performance"},
                        {"label": "Timeline Data", "value": "timeline"},
                        {"label": "Status Reports", "value": "status"}
                    ],
                    value=["projects"],
                    id="eng-export-options"
                ),
                html.Br(),
                dbc.Button("📥 Download Excel",
                           color="success", className="me-2"),
                dbc.Button("📄 Download PDF", color="danger")
            ])
        ])
        return True, "Export Engineering Data", content

    elif button_id == "eng-report-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Engineering Department Report"),
                html.P(
                    "Comprehensive analysis of projects, budget, and performance metrics."),
                html.Hr(),
                html.H6("Executive Summary"),
                html.Ul([
                    html.Li("Ongoing projects: 8 (2 new projects started)"),
                    html.Li("Completed projects: 24 (↑ 15% vs last quarter)"),
                    html.Li("Budget utilization: ₹2,500 Lac (75% of allocated)"),
                    html.Li("Project efficiency: 76% (↑ 8% vs last month)")
                ]),
                html.Hr(),
                html.H6("Key Insights"),
                html.Ul([
                    html.Li("Road construction projects showing good progress"),
                    html.Li("Water supply projects on track"),
                    html.Li("Sewerage projects need attention"),
                    html.Li("Budget utilization within planned limits")
                ])
            ])
        ])
        return True, "Engineering Detailed Report", content

    return is_open, "", ""
