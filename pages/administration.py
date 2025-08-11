import dash
from dash import html, dcc, callback, Output, Input, State
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
from database import fetch_engineering_projects

dash.register_page(__name__, path="/administration", name="Administration")

layout = dbc.Container([
    # Header with filters
    dbc.Row([
        dbc.Col([
            html.H2("Administration Department Dashboard"),
            html.P("Staff, attendance, and project management analytics",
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
                                id='admin-date-range',
                                start_date=datetime.now() - timedelta(days=30),
                                end_date=datetime.now(),
                                display_format='DD/MM/YYYY'
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Zone:"),
                            # TODO: Customize zone options according to your city's administrative zones
                            dcc.Dropdown(
                                id='admin-zone-filter',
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
                            html.Label("Staff Category:"),
                            # TODO: Customize staff categories according to your organization's hierarchy
                            dcc.Dropdown(
                                id='admin-staff-filter',
                                options=[
                                    {'label': 'All Staff', 'value': 'all'},
                                    {'label': 'Officers', 'value': 'officers'},
                                    {'label': 'Supervisors', 'value': 'supervisors'},
                                    {'label': 'Clerks', 'value': 'clerks'},
                                    {'label': 'Assistants', 'value': 'assistants'},
                                    {'label': 'Managers', 'value': 'managers'}
                                    # TODO: Add or modify staff categories based on your organization's structure
                                ],
                                value='all',
                                clearable=False
                            )
                        ], md=3),
                        dbc.Col([
                            html.Label("Actions:"),
                            html.Br(),
                            dbc.Button(
                                "📊 Export Data", id="admin-export-btn", color="success", size="sm"),
                            html.Br(),
                            dbc.Button("📈 Detailed Report", id="admin-report-btn",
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
                html.H5("Staff Attendance Rate", className="card-title"),
                html.H3(id="attendance-rate", className="card-text"),
                html.P(id="attendance-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Total Staff", className="card-title"),
                html.H3(id="total-staff", className="card-text"),
                html.P(id="staff-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Active Projects", className="card-title"),
                html.H3(id="active-projects", className="card-text"),
                html.P(id="projects-change", className="text-muted")
            ])
        ]), md=3),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H5("Budget Utilization", className="card-title"),
                html.H3(id="budget-utilization", className="card-text"),
                html.P(id="budget-change", className="text-muted")
            ])
        ]), md=3),
    ], className="mb-4"),

    # Charts Row 1
    dbc.Row([
        dbc.Col([
            html.H5("Staff Distribution by Zone"),
            dcc.Graph(id="staff-distribution-chart", style={"height": "300px"})
        ], md=6),
        dbc.Col([
            html.H5("Project Completion Rate by Month"),
            dcc.Graph(id="project-completion-chart", style={"height": "300px"})
        ], md=6),
    ], className="mb-4"),

    # Charts Row 2
    dbc.Row([
        dbc.Col([
            html.H5("Staff Attendance Trends"),
            dcc.Graph(id="attendance-trends-chart", style={"height": "300px"})
        ], md=6),
        dbc.Col([
            html.H5("Budget Utilization by Department"),
            dcc.Graph(id="budget-utilization-chart", style={"height": "300px"})
        ], md=6),
    ]),



    # Modal for detailed reports
    dbc.Modal([
        dbc.ModalHeader(dbc.ModalTitle(id="admin-modal-title")),
        dbc.ModalBody(id="admin-modal-content"),
        dbc.ModalFooter(
            dbc.Button("Close", id="close-admin-modal", className="ms-auto")
        ),
    ], id="admin-detail-modal", size="xl"),

], fluid=True)

# Callbacks for interactive features


@callback(
    [Output("attendance-rate", "children", allow_duplicate=True),
     Output("attendance-change", "children", allow_duplicate=True),
     Output("total-staff", "children", allow_duplicate=True),
     Output("staff-change", "children", allow_duplicate=True),
     Output("active-projects", "children", allow_duplicate=True),
     Output("projects-change", "children", allow_duplicate=True),
     Output("budget-utilization", "children", allow_duplicate=True),
     Output("budget-change", "children", allow_duplicate=True)],
    [Input("admin-date-range", "start_date"),
     Input("admin-date-range", "end_date"),
     Input("admin-zone-filter", "value"),
     Input("admin-staff-filter", "value")],
    prevent_initial_call=True
)
def update_admin_metrics(start_date, end_date, zone, staff_category):
    """Update administration metrics based on filters"""
    # TODO: Replace these placeholder values with actual data from your administration system
    # Generate realistic administrative metrics
    attendance_rate = "92.5%"  # TODO: Update with actual attendance rate
    attendance_change = "↑ 3.2% vs last month"  # TODO: Calculate actual attendance change
    total_staff = "450"  # TODO: Update with actual staff count
    staff_change = "↑ 2.1% vs last quarter"  # TODO: Calculate actual staff changes
    active_projects = "12"  # TODO: Update with actual number of active projects
    projects_change = "3 new projects started"  # TODO: Update with actual project status
    budget_utilization = "68.3%"  # TODO: Update with actual budget utilization
    budget_change = "On track with budget plan"  # TODO: Update with actual budget status

    return attendance_rate, attendance_change, total_staff, staff_change, active_projects, projects_change, budget_utilization, budget_change


@callback(
    Output("staff-distribution-chart", "figure"),
    [Input("admin-date-range", "start_date"),
     Input("admin-date-range", "end_date"),
     Input("admin-staff-filter", "value")],
    prevent_initial_call=True
)
def update_staff_distribution_chart(start_date, end_date, staff_category):
    """Update staff distribution chart"""
    # TODO: Replace these placeholder values with actual zone and staff distribution data
    # Generate realistic staff distribution data
    zones = ['Zone 1', 'Zone 2', 'Zone 3', 'Zone 4', 'Zone 5', 'Zone 6', 'Zone 7', 'Zone 8', 'Zone 9', 'Zone 10', 'Zone 11', 'Zone 12', 'Zone 13', 'Zone 14', 'Zone 15']  # TODO: Update with your actual zones
    staff_counts = [32, 28, 35, 30, 33, 29, 31, 34, 27, 36, 30, 32, 28, 35, 31]  # TODO: Update with actual staff counts per zone

    fig = go.Figure(go.Bar(
        x=zones,
        y=staff_counts,
        marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    ))
    fig.update_layout(
        title="Staff Distribution by Zone",
        xaxis_title="Zones",
        yaxis_title="Number of Staff",
        height=300
    )
    return fig


@callback(
    Output("project-completion-chart", "figure"),
    [Input("admin-date-range", "start_date"),
     Input("admin-date-range", "end_date"),
     Input("admin-zone-filter", "value")],
    prevent_initial_call=True
)
def update_project_completion_chart(start_date, end_date, zone):
    """Update project completion chart"""
    # Generate realistic project completion data
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    completion_rates = [60, 65, 70, 75, 80, 85, 90, 92, 95, 93, 91, 92]

    fig = go.Figure(go.Scatter(
        x=months,
        y=completion_rates,
        mode='lines+markers',
        name='Completion Rate',
        line=dict(color='#4ECDC4', width=3),
        marker=dict(size=8)
    ))
    fig.update_layout(
        title="Project Completion Rate Trend",
        xaxis_title="Month",
        yaxis_title="Completion Rate (%)",
        height=300,
        hovermode='x unified'
    )
    return fig


@callback(
    Output("attendance-trends-chart", "figure"),
    [Input("admin-date-range", "start_date"),
     Input("admin-date-range", "end_date"),
     Input("admin-zone-filter", "value")],
    prevent_initial_call=True
)
def update_attendance_trends_chart(start_date, end_date, zone):
    """Update attendance trends chart"""
    # Generate realistic attendance trends data
    days = list(range(1, 31))
    attendance_rates = [88, 90, 89, 91, 93, 92, 94, 91, 93, 95, 92, 94, 96,
                        93, 95, 97, 94, 96, 98, 95, 97, 99, 96, 98, 100, 97, 99, 101, 98, 100]

    fig = go.Figure(go.Scatter(
        x=days,
        y=attendance_rates,
        mode='lines+markers',
        name='Attendance Rate',
        line=dict(color='#FF6B6B', width=2),
        marker=dict(size=4)
    ))
    fig.update_layout(
        title="Daily Attendance Trend",
        xaxis_title="Day",
        yaxis_title="Attendance Rate (%)",
        height=300
    )
    return fig


@callback(
    Output("budget-utilization-chart", "figure", allow_duplicate=True),
    [Input("admin-date-range", "start_date"),
     Input("admin-date-range", "end_date"),
     Input("admin-zone-filter", "value")],
    prevent_initial_call=True
)
def update_budget_utilization_chart(start_date, end_date, zone):
    """Update budget utilization chart"""
    departments = ['Property Tax', 'Administration',
                   'Engineering', 'Health & Sanitation']
    utilization_rates = [75, 68, 82, 71]

    fig = go.Figure(go.Bar(
        x=departments,
        y=utilization_rates,
        marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    ))
    fig.update_layout(
        title="Budget Utilization by Department",
        xaxis_title="Department",
        yaxis_title="Utilization Rate (%)",
        height=300
    )
    return fig

# Tab content callbacks




# Modal callbacks


@callback(
    [Output("admin-detail-modal", "is_open"),
     Output("admin-modal-title", "children"),
     Output("admin-modal-content", "children")],
    [Input("admin-export-btn", "n_clicks"),
     Input("admin-report-btn", "n_clicks"),
     Input("close-admin-modal", "n_clicks")],
    [State("admin-detail-modal", "is_open")],
    prevent_initial_call=True
)
def toggle_admin_modal(export_clicks, report_clicks, close_clicks, is_open):
    """Handle admin modal opening/closing"""
    ctx = dash.callback_context
    if not ctx.triggered:
        return is_open, "", ""

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]

    if button_id == "close-admin-modal":
        return False, "", ""

    elif button_id == "admin-export-btn":
        content = dbc.Row([
            dbc.Col([
                html.H6("Export Options"),
                html.P("Select the data you want to export:"),
                dbc.Checklist(
                    options=[
                        {"label": "Staff Summary", "value": "staff"},
                        {"label": "Attendance Data", "value": "attendance"},
                        {"label": "Project Status", "value": "projects"},
                        {"label": "Budget Analysis", "value": "budget"},
                        {"label": "Performance Metrics", "value": "performance"}
                    ],
                    value=["staff"],
                    id="admin-export-options"
                ),
                html.Br(),
                dbc.Button("📥 Download Excel",
                           color="success", className="me-2"),
                dbc.Button("📄 Download PDF", color="danger")
            ])
        ])
        return True, "Export Administration Data", content

    elif button_id == "admin-report-btn":
        content = dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H4("🏛️ Administration Department - Comprehensive Report", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📊 Executive Summary", className="card-title"),
                            dbc.Row([
                                dbc.Col([
                                    html.Div([
                                        html.H4("450", className="text-primary"),
                                        html.P("Total Staff", className="text-muted mb-0"),
                                        html.Small("↑ 2.1% vs last quarter", className="text-success")
                                    ])
                                ], md=3),
                                dbc.Col([
                                    html.Div([
                                        html.H4("92.5%", className="text-success"),
                                        html.P("Attendance Rate", className="text-muted mb-0"),
                                        html.Small("↑ 3.2% vs last month", className="text-success")
                                    ])
                                ], md=3),
                                dbc.Col([
                                    html.Div([
                                        html.H4("12", className="text-info"),
                                        html.P("Active Projects", className="text-muted mb-0"),
                                        html.Small("3 new started", className="text-success")
                                    ])
                                ], md=3),
                                dbc.Col([
                                    html.Div([
                                        html.H4("68.3%", className="text-warning"),
                                        html.P("Budget Utilization", className="text-muted mb-0"),
                                        html.Small("On track", className="text-success")
                                    ])
                                ], md=3)
                            ])
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("👥 Staff Analysis", className="card-title"),
                            dbc.Row([
                                dbc.Col([
                                    html.H6("Staff Distribution by Category", className="text-primary"),
                                    html.Table([
                                        html.Tr([html.Th("Category"), html.Th("Count"), html.Th("% of Total"), html.Th("Avg. Experience")]),
                                        html.Tr([html.Td("Officers"), html.Td("75"), html.Td("16.7%"), html.Td("15.2 years")]),
                                        html.Tr([html.Td("Supervisors"), html.Td("120"), html.Td("26.7%"), html.Td("12.8 years")]),
                                        html.Tr([html.Td("Clerks"), html.Td("180"), html.Td("40.0%"), html.Td("8.5 years")]),
                                        html.Tr([html.Td("Assistants"), html.Td("60"), html.Td("13.3%"), html.Td("5.2 years")]),
                                        html.Tr([html.Td("Managers"), html.Td("15"), html.Td("3.3%"), html.Td("18.5 years")])
                                    ], className="table table-striped table-sm")
                                ], md=6),
                                dbc.Col([
                                    html.H6("Zone-wise Staff Allocation", className="text-primary"),
                                    html.Table([
                                        html.Tr([html.Th("Zone"), html.Th("Staff Count"), html.Th("Workload")]),
                                        html.Tr([html.Td("Zone 1 - Central"), html.Td("32"), html.Td("High")]),
                                        html.Tr([html.Td("Zone 2 - North"), html.Td("28"), html.Td("Medium")]),
                                        html.Tr([html.Td("Zone 3 - South"), html.Td("35"), html.Td("High")]),
                                        html.Tr([html.Td("Zone 4 - East"), html.Td("30"), html.Td("Medium")]),
                                        html.Tr([html.Td("Zone 5 - West"), html.Td("33"), html.Td("High")])
                                    ], className="table table-striped table-sm")
                                ], md=6)
                            ])
                        ])
                    ], className="mb-3")
                ], md=6),
                dbc.Col([
                    html.H5("📈 Performance Insights", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🎯 Key Achievements", className="card-title"),
                            html.Ul([
                                html.Li("Staff efficiency improved by 12.3% this quarter"),
                                html.Li("Digital transformation project at 75% completion"),
                                html.Li("Inter-department coordination enhanced by 18.5%"),
                                html.Li("Budget optimization saved ₹45 Lac this quarter"),
                                html.Li("Staff satisfaction rate increased to 87.3%")
                            ])
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📊 Project Status Overview", className="card-title"),
                            html.Table([
                                html.Tr([html.Th("Project"), html.Th("Status"), html.Th("Progress"), html.Th("Timeline")]),
                                html.Tr([html.Td("Digital Transformation"), html.Td("In Progress"), html.Td("75%"), html.Td("On Track")]),
                                html.Tr([html.Td("Staff Training Program"), html.Td("Completed"), html.Td("100%"), html.Td("Completed")]),
                                html.Tr([html.Td("Process Automation"), html.Td("In Progress"), html.Td("60%"), html.Td("Delayed")]),
                                html.Tr([html.Td("Infrastructure Upgrade"), html.Td("Planning"), html.Td("25%"), html.Td("On Track")])
                            ], className="table table-striped table-sm")
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🚀 Strategic Recommendations", className="card-title"),
                            html.Ul([
                                html.Li("Continue digital transformation initiatives"),
                                html.Li("Implement advanced analytics for better decision making"),
                                html.Li("Enhance staff training programs"),
                                html.Li("Optimize resource allocation across zones"),
                                html.Li("Strengthen inter-department communication")
                            ])
                        ])
                    ])
                ], md=6)
            ])
        ], fluid=True)
        return True, "🏛️ Administration Department - Comprehensive Report", content

    return is_open, "", ""
