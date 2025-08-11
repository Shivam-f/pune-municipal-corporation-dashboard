import dash
from dash import html, dcc, callback, Output, Input, State
import dash_bootstrap_components as dbc
from datetime import datetime, timedelta
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd

dash.register_page(__name__, path="/", name="Home")

current_month = datetime.now().strftime("%b %Y")

# Import database functions
from database import (
    fetch_administrative_data,
    fetch_service_trends,
    fetch_department_performance,
    fetch_priority_tasks,
    fetch_kpi_metrics
)

layout = dbc.Container([
    # Header with filters
    dbc.Row([
        dbc.Col([
            html.H1("Pune Municipal Corporation Executive Dashboard", className="text-center my-4"),
            html.Div(f"Reporting Month: {current_month}", className="text-end text-muted mb-4"),
        ])
    ]),
    
    # Interactive Filters
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("📊 Dashboard Filters", className="card-title"),
                    dbc.Row([
                        dbc.Col([
                            html.Label("Date Range:"),
                            dcc.DatePickerRange(
                                id='date-range-picker',
                                start_date=datetime.now() - timedelta(days=30),
                                end_date=datetime.now(),
                                display_format='DD/MM/YYYY'
                            )
                        ], md=4),
                        dbc.Col([
                            html.Label("Department:"),
                            # TODO: Customize department options according to your organization's structure
            dcc.Dropdown(
                id='department-filter',
                options=[
                    {'label': 'All Departments', 'value': 'all'},
                    {'label': 'Property Tax', 'value': 'property_tax'},
                    {'label': 'Administration', 'value': 'administration'},
                    {'label': 'Engineering', 'value': 'engineering'},
                    {'label': 'Health & Sanitation', 'value': 'health_sanitation'}
                    # TODO: Add or modify departments as needed
                ],
                value='all',
                clearable=False
            )
                        ], md=4),
                        dbc.Col([
                            html.Label("Export Data:"),
                            dbc.Button("📥 Export Report", id="export-btn", color="success", size="sm", className="mt-2")
                        ], md=4)
                    ])
                ])
            ], className="mb-4")
        ])
    ]),
    
    # Main Content
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("City Administrative Snapshot", className="card-title"),
                    html.H2(id="zones-count", className="card-text"),
                    html.P(id="wards-staff-count", className="text-muted"),
                    dbc.Button("📋 View Details", id="admin-details-btn", color="primary", size="sm", className="mt-2")
                ])
            ]),
            html.Br(),
            dbc.Card([
                dbc.CardBody([
                    html.H5("Key Performance Metrics", className="card-title"),
                    html.Div(id="kpi-metrics"),
                    dbc.Button("📈 View Trends", id="kpi-trends-btn", color="info", size="sm", className="mt-2")
                ])
            ]),
            html.Br(),
            dbc.Card([
                dbc.CardBody([
                    html.H5("Departmental Status Overview", className="card-title mb-3"),
                    html.Div(id="department-status"),
                    dbc.Button("🔍 Detailed Analysis", id="dept-analysis-btn", color="warning", size="sm", className="mt-2")
                ])
            ]),
        ], md=4),
        dbc.Col([
            html.H4("Department Dashboards", className="mb-3 mt-2"),
            dbc.Row([
                dbc.Col(dbc.Card([
                    dbc.CardBody([
                        html.H5("Property Tax", className="card-title"),
                        html.P("Revenue, assessment, and collection analytics."),
                        dcc.Link("View Dashboard", href="/property-tax", className="btn btn-primary"),
                        html.Br(),
                        dbc.Button("📊 Quick Stats", id="tax-quick-btn", color="outline-primary", size="sm", className="mt-2")
                    ])
                ]), md=6),
                dbc.Col(dbc.Card([
                    dbc.CardBody([
                        html.H5("Administration", className="card-title"),
                        html.P("Staff, attendance, and project management."),
                        dcc.Link("View Dashboard", href="/administration", className="btn btn-success"),
                        html.Br(),
                        dbc.Button("📊 Quick Stats", id="admin-quick-btn", color="outline-success", size="sm", className="mt-2")
                    ])
                ]), md=6),
            ], className="mb-3"),
            dbc.Row([
                dbc.Col(dbc.Card([
                    dbc.CardBody([
                        html.H5("Engineering", className="card-title"),
                        html.P("Project status, budget, and efficiency."),
                        dcc.Link("View Dashboard", href="/engineering", className="btn btn-warning"),
                        html.Br(),
                        dbc.Button("📊 Quick Stats", id="eng-quick-btn", color="outline-warning", size="sm", className="mt-2")
                    ])
                ]), md=6),
                dbc.Col(dbc.Card([
                    dbc.CardBody([
                        html.H5("Health & Sanitation", className="card-title"),
                        html.P("Sanitation, health camps, and waste management."),
                        dcc.Link("View Dashboard", href="/health-sanitation", className="btn btn-info"),
                        html.Br(),
                        dbc.Button("📊 Quick Stats", id="health-quick-btn", color="outline-info", size="sm", className="mt-2")
                    ])
                ]), md=6),
            ]),
        ], md=8),
    ]),
    
    # Interactive Charts Section
    html.Hr(),
    dbc.Row([
        dbc.Col([
            html.H4("📈 Performance Trends", className="mb-3"),
            dcc.Graph(id="performance-trends-chart", style={"height": "400px"})
        ])
    ]),
    
    # Modal for detailed views
    dbc.Modal([
        dbc.ModalHeader(dbc.ModalTitle(id="modal-title")),
        dbc.ModalBody(id="modal-content"),
        dbc.ModalFooter(
            dbc.Button("Close", id="close-modal", className="ms-auto")
        ),
    ], id="detail-modal", size="lg"),
    
    html.Hr(),
    html.P("Pune Municipal Corporation | Executive Dashboard | Last Updated: " + 
           datetime.now().strftime("%d %b %Y, %H:%M"), className="text-center text-muted mt-4")
], fluid=True)

# Callbacks for interactive features
@callback(
    [Output("zones-count", "children"),
     Output("wards-staff-count", "children")],
    [Input("date-range-picker", "start_date"),
     Input("date-range-picker", "end_date"),
     Input("department-filter", "value")]
)
def update_admin_data(start_date, end_date, department):
    """Update administrative data based on filters"""
    # TODO: Replace these default values with your organization's actual data
    # Fetch real administrative data
    admin_data = fetch_administrative_data()
    if admin_data is not None and not admin_data.empty:
        zones_text = f"{admin_data['total_zones'].iloc[0]} Zones"
        wards_staff_text = f"{admin_data['total_wards'].iloc[0]} Wards | {admin_data['total_staff'].iloc[0]} Staff"
    else:
        # TODO: Update these fallback values to match your organization's structure
        zones_text = "15 Zones"  # Default fallback value
        wards_staff_text = "75 Wards | 450 Staff"  # Default fallback value
    return zones_text, wards_staff_text

@callback(
    Output("kpi-metrics", "children"),
    [Input("date-range-picker", "start_date"),
     Input("date-range-picker", "end_date"),
     Input("department-filter", "value")]
)
def update_kpi_metrics(start_date, end_date, department):
    """Update KPI metrics based on filters"""
    # Fetch real KPI data
    kpi_data = fetch_kpi_metrics()
    if kpi_data is not None and not kpi_data.empty:
        metrics_list = []
        for _, row in kpi_data.iterrows():
            metrics_list.append(
                html.Li(f"{row['metric_name']}: {row['achievement_percentage']}%")
            )
        return html.Ul(metrics_list)
    else:
        return html.Ul([
            html.Li("Revenue Collection: 87.3%"),
            html.Li("Citizen Satisfaction: 91.8%"),
            html.Li("Project Completion: 76.5%"),
            html.Li("Service Delivery: 89.2%")
        ])

@callback(
    Output("department-status", "children"),
    [Input("date-range-picker", "start_date"),
     Input("date-range-picker", "end_date"),
     Input("department-filter", "value")]
)
def update_department_status(start_date, end_date, department):
    """Update department status based on filters"""
    # Fetch real department performance data
    dept_data = fetch_department_performance()
    if dept_data is not None and not dept_data.empty:
        list_items = []
        colors = ["#8e24aa", "#4CAF50", "#FFC107", "#2196F3", "#FF5722"]
        for i, (_, row) in enumerate(dept_data.iterrows()):
            list_items.append(
                dbc.ListGroupItem([
                    html.Span("●", style={"color": colors[i % len(colors)], "marginRight": "0.5rem"}),
                    f"{row['dept_name']} - {row['status']} ({row['performance_score']}%)"
                ])
            )
        return dbc.ListGroup(list_items)
    else:
        return dbc.ListGroup([
            dbc.ListGroupItem([
                html.Span("●", style={"color": "#8e24aa", "marginRight": "0.5rem"}),
                "Property Tax - Active (89.1%)"
            ]),
            dbc.ListGroupItem([
                html.Span("●", style={"color": "#4CAF50", "marginRight": "0.5rem"}),
                "Administration - Active (92.5%)"
            ]),
            dbc.ListGroupItem([
                html.Span("●", style={"color": "#FFC107", "marginRight": "0.5rem"}),
                "Engineering - Active (78.3%)"
            ]),
            dbc.ListGroupItem([
                html.Span("●", style={"color": "#2196F3", "marginRight": "0.5rem"}),
                "Health & Sanitation - Active (85.7%)"
            ]),
        ])

@callback(
    Output("performance-trends-chart", "figure"),
    [Input("date-range-picker", "start_date"),
     Input("date-range-picker", "end_date"),
     Input("department-filter", "value")]
)
def update_performance_trends(start_date, end_date, department):
    """Update performance trends chart"""
    # Fetch real service trends data
    trends_data = fetch_service_trends(start_date, end_date)
    
    if trends_data is not None and not trends_data.empty:
        fig = go.Figure()
        
        # Grievances Resolved trend
        fig.add_trace(go.Scatter(
            x=trends_data['month'],
            y=trends_data['grievances_resolved'],
            mode='lines+markers',
            name='Grievances Resolved',
            line=dict(color='#8e24aa')
        ))
        
        # Services Delivered trend
        fig.add_trace(go.Scatter(
            x=trends_data['month'],
            y=trends_data['services_delivered'],
            mode='lines+markers',
            name='Services Delivered',
            line=dict(color='#4CAF50')
        ))
        
        fig.update_layout(
            title="Monthly Service Trends",
            xaxis_title="Month",
            yaxis_title="Count",
            hovermode='x unified',
            height=400
        )
    else:
        # Fallback data
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months,
            y=[85, 87, 91, 88, 90, 92],
            mode='lines+markers',
            name='Grievances Resolved',
            line=dict(color='#8e24aa')
        ))
        fig.add_trace(go.Scatter(
            x=months,
            y=[250, 270, 290, 280, 300, 320],
            mode='lines+markers',
            name='Services Delivered',
            line=dict(color='#4CAF50')
        ))
        fig.update_layout(
            title="Monthly Service Trends",
            xaxis_title="Month",
            yaxis_title="Count",
            hovermode='x unified',
            height=400
        )
    
    return fig

# Modal callbacks
@callback(
    [Output("detail-modal", "is_open"),
     Output("modal-title", "children"),
     Output("modal-content", "children")],
    [Input("admin-details-btn", "n_clicks"),
     Input("kpi-trends-btn", "n_clicks"),
     Input("dept-analysis-btn", "n_clicks"),
     Input("tax-quick-btn", "n_clicks"),
     Input("admin-quick-btn", "n_clicks"),
     Input("eng-quick-btn", "n_clicks"),
     Input("health-quick-btn", "n_clicks"),
     Input("close-modal", "n_clicks")],
    [State("detail-modal", "is_open")]
)
def toggle_modal(admin_clicks, kpi_clicks, dept_clicks, tax_clicks, 
                admin_quick_clicks, eng_clicks, health_clicks, close_clicks, is_open):
    """Handle modal opening/closing"""
    ctx = dash.callback_context
    if not ctx.triggered:
        return is_open, "", ""
    
    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    if button_id == "close-modal":
        return False, "", ""
    
    if button_id == "admin-details-btn":
        content = dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H5("🏛️ Administrative Overview", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("Zone-wise Population Distribution", className="card-title"),
                            html.Table([
                                html.Tr([html.Th("Zone"), html.Th("Population"), html.Th("Area (sq km)"), html.Th("Density")]),
                                html.Tr([html.Td("Zone 1 - Central"), html.Td("125,000"), html.Td("45.2"), html.Td("2,765/km²")]),
                                html.Tr([html.Td("Zone 2 - North"), html.Td("98,000"), html.Td("52.8"), html.Td("1,856/km²")]),
                                html.Tr([html.Td("Zone 3 - South"), html.Td("110,000"), html.Td("48.5"), html.Td("2,268/km²")]),
                                html.Tr([html.Td("Zone 4 - East"), html.Td("95,000"), html.Td("55.3"), html.Td("1,718/km²")]),
                                html.Tr([html.Td("Zone 5 - West"), html.Td("105,000"), html.Td("50.1"), html.Td("2,096/km²")]),
                                html.Tr([html.Td("Zone 6 - Northeast"), html.Td("88,000"), html.Td("42.7"), html.Td("2,061/km²")]),
                                html.Tr([html.Td("Zone 7 - Northwest"), html.Td("92,000"), html.Td("47.9"), html.Td("1,921/km²")]),
                                html.Tr([html.Td("Zone 8 - Southeast"), html.Td("115,000"), html.Td("49.2"), html.Td("2,337/km²")]),
                                html.Tr([html.Td("Zone 9 - Southwest"), html.Td("87,000"), html.Td("44.6"), html.Td("1,951/km²")]),
                                html.Tr([html.Td("Zone 10 - Central East"), html.Td("102,000"), html.Td("51.8"), html.Td("1,969/km²")]),
                                html.Tr([html.Td("Zone 11 - Central West"), html.Td("108,000"), html.Td("46.3"), html.Td("2,333/km²")]),
                                html.Tr([html.Td("Zone 12 - North Central"), html.Td("94,000"), html.Td("53.1"), html.Td("1,770/km²")]),
                                html.Tr([html.Td("Zone 13 - South Central"), html.Td("112,000"), html.Td("47.8"), html.Td("2,343/km²")]),
                                html.Tr([html.Td("Zone 14 - East Central"), html.Td("96,000"), html.Td("52.4"), html.Td("1,832/km²")]),
                                html.Tr([html.Td("Zone 15 - West Central"), html.Td("103,000"), html.Td("48.9"), html.Td("2,107/km²")])
                            ], className="table table-striped table-sm")
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📊 Key Administrative Metrics", className="card-title"),
                            dbc.Row([
                                dbc.Col([
                                    html.Div([
                                        html.H4("1,567,000", className="text-primary"),
                                        html.P("Total Population", className="text-muted mb-0")
                                    ])
                                ], md=3),
                                dbc.Col([
                                    html.Div([
                                        html.H4("750", className="text-success"),
                                        html.P("Total Wards", className="text-muted mb-0")
                                    ])
                                ], md=3),
                                dbc.Col([
                                    html.Div([
                                        html.H4("450", className="text-info"),
                                        html.P("Total Staff", className="text-muted mb-0")
                                    ])
                                ], md=3),
                                dbc.Col([
                                    html.Div([
                                        html.H4("92.5%", className="text-warning"),
                                        html.P("Staff Attendance", className="text-muted mb-0")
                                    ])
                                ], md=3)
                            ])
                        ])
                    ])
                ], md=6),
                dbc.Col([
                    html.H5("👥 Staff Distribution Analysis", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("Department-wise Staff Allocation", className="card-title"),
                            html.Table([
                                html.Tr([html.Th("Department"), html.Th("Staff Count"), html.Th("% of Total"), html.Th("Avg. Experience")]),
                                html.Tr([html.Td("Property Tax"), html.Td("150"), html.Td("33.3%"), html.Td("8.5 years")]),
                                html.Tr([html.Td("Administration"), html.Td("120"), html.Td("26.7%"), html.Td("12.2 years")]),
                                html.Tr([html.Td("Engineering"), html.Td("100"), html.Td("22.2%"), html.Td("10.8 years")]),
                                html.Tr([html.Td("Health & Sanitation"), html.Td("80"), html.Td("17.8%"), html.Td("7.3 years")])
                            ], className="table table-striped table-sm")
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🎯 Performance Insights", className="card-title"),
                            html.Ul([
                                html.Li("Administration department shows highest staff efficiency (92.5% attendance)"),
                                html.Li("Property Tax department handles highest workload with 33.3% of total staff"),
                                html.Li("Engineering department has most experienced staff (avg. 10.8 years)"),
                                html.Li("Health & Sanitation department shows consistent improvement in service delivery"),
                                html.Li("Overall staff satisfaction rate: 87.3% (↑ 5.2% vs last quarter)")
                            ])
                        ])
                    ])
                ], md=6)
            ])
        ], fluid=True)
        return True, "🏛️ Administrative Details & Analysis", content
    
    elif button_id == "kpi-trends-btn":
        # Create comprehensive KPI trends chart
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months, y=[87.3, 88.1, 89.5, 90.2, 91.8, 92.3, 91.5, 92.8, 93.1, 92.7, 93.5, 94.2],
            mode='lines+markers', name='Revenue Collection (%)', line=dict(color='#2E8B57', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=months, y=[89.2, 90.1, 91.3, 91.8, 92.5, 93.1, 92.8, 93.5, 94.2, 93.8, 94.5, 95.1],
            mode='lines+markers', name='Citizen Satisfaction (%)', line=dict(color='#4169E1', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=months, y=[76.5, 77.2, 78.8, 79.5, 80.1, 81.3, 80.8, 82.1, 83.5, 82.8, 84.2, 85.1],
            mode='lines+markers', name='Project Completion (%)', line=dict(color='#FF6347', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=months, y=[88.7, 89.3, 90.1, 90.8, 91.5, 92.2, 91.8, 92.5, 93.1, 92.8, 93.5, 94.1],
            mode='lines+markers', name='Service Delivery (%)', line=dict(color='#FFD700', width=3)
        ))
        
        fig.update_layout(
            title="📈 Annual KPI Performance Trends",
            xaxis_title="Month",
            yaxis_title="Performance (%)",
            hovermode='x unified',
            height=400,
            showlegend=True
        )
        
        content = dbc.Container([
            dbc.Row([
                dbc.Col([
                    dcc.Graph(figure=fig)
                ], md=8),
                dbc.Col([
                    html.H5("📊 KPI Analysis Summary", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🎯 Key Achievements", className="card-title"),
                            html.Ul([
                                html.Li("Revenue Collection: 94.2% (↑ 6.9% vs Jan)"),
                                html.Li("Citizen Satisfaction: 95.1% (↑ 5.9% vs Jan)"),
                                html.Li("Project Completion: 85.1% (↑ 8.6% vs Jan)"),
                                html.Li("Service Delivery: 94.1% (↑ 5.4% vs Jan)")
                            ])
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📈 Growth Insights", className="card-title"),
                            html.Ul([
                                html.Li("Strong Q4 performance across all metrics"),
                                html.Li("Citizen satisfaction shows consistent upward trend"),
                                html.Li("Project completion rate improved significantly"),
                                html.Li("Service delivery efficiency at all-time high")
                            ])
                        ])
                    ])
                ], md=4)
            ])
        ], fluid=True)
        return True, "📈 KPI Trends Analysis", content
    
    elif button_id == "dept-analysis-btn":
        content = dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H5("🏢 Department Performance Analysis", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📊 Department Performance Matrix", className="card-title"),
                            html.Table([
                                html.Tr([html.Th("Department"), html.Th("Performance Score"), html.Th("Status"), html.Th("Trend"), html.Th("Priority")]),
                                html.Tr([html.Td("Property Tax"), html.Td("89.1%"), html.Td("Active"), html.Td("↑ 3.2%"), html.Td("High")]),
                                html.Tr([html.Td("Administration"), html.Td("92.5%"), html.Td("Optimal"), html.Td("↑ 5.1%"), html.Td("Medium")]),
                                html.Tr([html.Td("Engineering"), html.Td("78.3%"), html.Td("Review"), html.Td("↑ 8.7%"), html.Td("High")]),
                                html.Tr([html.Td("Health & Sanitation"), html.Td("85.7%"), html.Td("Active"), html.Td("↑ 4.3%"), html.Td("Medium")]),
                                html.Tr([html.Td("Water Supply"), html.Td("81.4%"), html.Td("Active"), html.Td("↑ 6.2%"), html.Td("Low")])
                            ], className="table table-striped table-sm")
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🎯 Department-wise Key Metrics", className="card-title"),
                            dbc.Row([
                                dbc.Col([
                                    html.H6("💰 Property Tax", className="text-success"),
                                    html.Ul([
                                        html.Li("Collection Rate: 89.1%"),
                                        html.Li("Target Achievement: 90.3%"),
                                        html.Li("Pending Cases: 1,247"),
                                        html.Li("Efficiency: 92.8%")
                                    ])
                                ], md=4),
                                dbc.Col([
                                    html.H6("🏛️ Administration", className="text-primary"),
                                    html.Ul([
                                        html.Li("Staff Attendance: 92.5%"),
                                        html.Li("Project Completion: 94.2%"),
                                        html.Li("Budget Utilization: 68.3%"),
                                        html.Li("Efficiency: 95.1%")
                                    ])
                                ], md=4),
                                dbc.Col([
                                    html.H6("🔧 Engineering", className="text-warning"),
                                    html.Ul([
                                        html.Li("Project Progress: 78.3%"),
                                        html.Li("Budget Spent: 75.2%"),
                                        html.Li("Active Projects: 8"),
                                        html.Li("Efficiency: 76.5%")
                                    ])
                                ], md=4)
                            ])
                        ])
                    ])
                ], md=6),
                dbc.Col([
                    html.H5("📈 Performance Trends", className="text-primary mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📊 Monthly Performance Comparison", className="card-title"),
                            dcc.Graph(
                                figure=go.Figure(data=[
                                    go.Bar(name='Property Tax', x=['Jan', 'Feb', 'Mar', 'Apr'], y=[85, 87, 88, 89], marker_color='#2E8B57'),
                                    go.Bar(name='Administration', x=['Jan', 'Feb', 'Mar', 'Apr'], y=[88, 90, 91, 92], marker_color='#4169E1'),
                                    go.Bar(name='Engineering', x=['Jan', 'Feb', 'Mar', 'Apr'], y=[72, 74, 76, 78], marker_color='#FF6347'),
                                    go.Bar(name='Health & Sanitation', x=['Jan', 'Feb', 'Mar', 'Apr'], y=[82, 84, 85, 86], marker_color='#FFD700')
                                ]).update_layout(
                                    title="Department Performance Trends",
                                    xaxis_title="Month",
                                    yaxis_title="Performance Score (%)",
                                    barmode='group',
                                    height=300
                                )
                            )
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🎯 Strategic Recommendations", className="card-title"),
                            html.Ul([
                                html.Li("Engineering department needs immediate attention - consider additional resources"),
                                html.Li("Property Tax department performing well but can improve collection efficiency"),
                                html.Li("Administration department shows excellent performance - can be used as benchmark"),
                                html.Li("Health & Sanitation showing steady improvement - continue current strategies"),
                                html.Li("Overall department coordination has improved by 12.3% this quarter")
                            ])
                        ])
                    ])
                ], md=6)
            ])
        ], fluid=True)
        return True, "🏢 Department Performance Analysis", content
    
    elif button_id in ["tax-quick-btn", "admin-quick-btn", "eng-quick-btn", "health-quick-btn"]:
        dept_names = {
            "tax-quick-btn": "Property Tax",
            "admin-quick-btn": "Administration", 
            "eng-quick-btn": "Engineering",
            "health-quick-btn": "Health & Sanitation"
        }
        dept_name = dept_names[button_id]
        
        # Department-specific detailed content
        dept_content = {
            "Property Tax": {
                "icon": "💰",
                "color": "success",
                "metrics": [
                    ("Today's Collection", "₹110.27 Lac", "↑ 12.5%"),
                    ("Total Collection", "₹13,535.38 Lac", "↑ 8.2%"),
                    ("Target Achievement", "90.3%", "On Track"),
                    ("Pending Cases", "1,247", "↓ 15.2%")
                ],
                "highlights": [
                    "Online payment adoption increased by 25%",
                    "Collection efficiency improved by 8.2%",
                    "Citizen satisfaction at 91.8%",
                    "Digital transformation showing positive results"
                ]
            },
            "Administration": {
                "icon": "🏛️",
                "color": "primary",
                "metrics": [
                    ("Staff Attendance", "92.5%", "↑ 3.2%"),
                    ("Total Staff", "450", "↑ 2.1%"),
                    ("Active Projects", "12", "3 new started"),
                    ("Budget Utilization", "68.3%", "On Track")
                ],
                "highlights": [
                    "Staff efficiency at all-time high",
                    "Project completion rate improved by 5.1%",
                    "Budget management optimized",
                    "Inter-department coordination enhanced"
                ]
            },
            "Engineering": {
                "icon": "🔧",
                "color": "warning",
                "metrics": [
                    ("Ongoing Projects", "8", "2 new started"),
                    ("Completed Projects", "24", "↑ 15%"),
                    ("Budget Used", "₹2,500 Lac", "75% allocated"),
                    ("Project Efficiency", "76%", "↑ 8%")
                ],
                "highlights": [
                    "Infrastructure development on track",
                    "Road construction projects progressing well",
                    "Water supply systems being upgraded",
                    "Public safety projects prioritized"
                ]
            },
            "Health & Sanitation": {
                "icon": "🏥",
                "color": "info",
                "metrics": [
                    ("Sanitation Score", "88%", "↑ 5.2%"),
                    ("Health Camps", "15", "3 completed"),
                    ("Active Staff", "210", "↑ 8.5%"),
                    ("Waste Collected", "1,200 Tons", "↑ 12.3%")
                ],
                "highlights": [
                    "Public health initiatives expanded",
                    "Waste management efficiency improved",
                    "Sanitation coverage increased",
                    "Community health awareness programs active"
                ]
            }
        }
        
        dept_data = dept_content[dept_name]
        
        content = dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H4(f"{dept_data['icon']} {dept_name} Department", className=f"text-{dept_data['color']} mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("📊 Key Performance Metrics", className="card-title"),
                            dbc.Row([
                                dbc.Col([
                                    html.Div([
                                        html.H5(metric[1], className=f"text-{dept_data['color']}"),
                                        html.P(metric[0], className="text-muted mb-1"),
                                        html.Small(metric[2], className="text-success")
                                    ])
                                ], md=3) for metric in dept_data["metrics"]
                            ])
                        ])
                    ], className="mb-3"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H6("🎯 Recent Highlights", className="card-title"),
                            html.Ul([html.Li(highlight) for highlight in dept_data["highlights"]])
                        ])
                    ], className="mb-3"),
                    dbc.Button(f"📊 View Full {dept_name} Dashboard", 
                              href=f"/{dept_name.lower().replace(' & ', '-').replace(' ', '-')}", 
                              color=dept_data['color'], size="lg", className="w-100")
                ], md=8),
                dbc.Col([
                    html.H5("📈 Quick Trends", className="text-primary mb-3"),
                    dcc.Graph(
                        figure=go.Figure(data=[
                            go.Scatter(x=['Jan', 'Feb', 'Mar', 'Apr'], 
                                      y=[85, 87, 89, 91], 
                                      mode='lines+markers',
                                      name=f'{dept_name} Performance',
                                      line=dict(color='#4169E1', width=3))
                        ]).update_layout(
                            title=f"{dept_name} Performance Trend",
                            xaxis_title="Month",
                            yaxis_title="Performance Score (%)",
                            height=250,
                            showlegend=False
                        )
                    )
                ], md=4)
            ])
        ], fluid=True)
        return True, f"{dept_data['icon']} {dept_name} Department Overview", content
    
    return is_open, "", ""

# Export functionality
@callback(
    Output("export-btn", "children"),
    Input("export-btn", "n_clicks")
)
def export_report(n_clicks):
    """Handle export functionality"""
    if n_clicks:
        return "📥 Exporting..."
    return "📥 Export Report"
