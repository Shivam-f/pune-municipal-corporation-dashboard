import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# TODO: You can change the random seed value if you want different random data each time
# Set random seed for consistent data
random.seed(42)  # Change this value to get different random data patterns
np.random.seed(42)  # Make sure to change both random seeds to the same value

def parse_date_safely(date_value):
    """Safely parse date values from Dash components"""
    if date_value is None:
        return datetime.now()
    
    if isinstance(date_value, datetime):
        return date_value
    
    if isinstance(date_value, str):
        # Handle ISO format with time
        if 'T' in date_value:
            try:
                return datetime.fromisoformat(date_value.replace('Z', '+00:00'))
            except:
                # Fallback to just the date part
                date_part = date_value.split('T')[0]
                return datetime.strptime(date_part, '%Y-%m-%d')
        else:
            # Handle simple date format
            try:
                return datetime.strptime(date_value, '%Y-%m-%d')
            except:
                return datetime.now()
    
    return datetime.now()

# Database configuration for MySQL connection
# NOTE: In a production environment, these values should be stored in environment variables
# for better security and configuration management
# TODO: EDIT THIS SECTION - Replace with your actual database credentials
DB_CONFIG = {
    'host': 'your_host',  # Database server hostname or IP - REPLACE WITH YOUR DATABASE HOST
    'database': 'municipal_corp_db',  # Name of the database - REPLACE WITH YOUR DATABASE NAME
    'user': 'your_username',  # Database username - REPLACE WITH YOUR DATABASE USERNAME
    'password': 'your_password'  # Database password - REPLACE WITH YOUR DATABASE PASSWORD
}

# Flag to control whether to use generated data or real database
# Set to True to use generated data, False to use actual database connection
# TODO: CHANGE THIS FLAG when you're ready to connect to a real database
# - Set to True during development or when no database is available
# - Set to False when you want to use your actual database connection
USE_GENERATED_DATA = True

def get_database_connection():
    """Create a database connection that can be reused"""
    if USE_GENERATED_DATA:
        return None
    
    try:
        import mysql.connector
        from mysql.connector import Error
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Exception as e:
        print(f"Error connecting to MySQL database: {e}")
        return None

# ============================================================================
# ADMINISTRATIVE DATA GENERATION
# ============================================================================

def generate_administrative_data():
    """Generate realistic administrative overview data"""
    # TODO: Edit these values to match your municipal corporation's actual data
    # You can customize the number of zones, wards, and staff according to your organization
    return pd.DataFrame({
        'total_zones': [15],  # TODO: Replace with your actual number of zones
        'total_wards': [75],  # TODO: Replace with your actual number of wards
        'total_staff': [450]  # TODO: Replace with your actual staff count
    })

def generate_service_trends(start_date, end_date):
    """Generate realistic citizen services and grievances data"""
    start_date = parse_date_safely(start_date)
    end_date = parse_date_safely(end_date)
    
    # Generate monthly data between start and end dates
    months = []
    current_date = start_date
    while current_date <= end_date:
        months.append(current_date.strftime('%b'))
        if current_date.month == 12:
            current_date = datetime(current_date.year + 1, 1, 1)
        else:
            current_date = datetime(current_date.year, current_date.month + 1, 1)
    
    # Create realistic data with seasonal variations
    base_services = 250
    base_grievances = 80
    
    data = {
        'month': months,
        'services_delivered': [
            int(base_services + random.uniform(-30, 50) + 
                (20 if m in ['Jan', 'Feb', 'Mar'] else 0) +  # Higher in early year
                (15 if m in ['Jun', 'Jul', 'Aug'] else 0))   # Monsoon season
            for m in months
        ],
        'grievances_resolved': [
            int(base_grievances + random.uniform(-15, 25) + 
                (10 if m in ['Apr', 'May'] else 0) +  # Summer issues
                (8 if m in ['Jun', 'Jul'] else 0))    # Monsoon issues
            for m in months
        ]
    }
    
    return pd.DataFrame(data)

def generate_department_performance():
    """Generate realistic department performance metrics"""
    # TODO: Customize these departments to match your municipal corporation's structure
    departments = ['Administration', 'Engineering', 'Health & Sanitation', 'Property Tax', 'Water Supply']
    
    # TODO: Update the status of each department as needed
    statuses = ['Active', 'Active', 'Active', 'Under Review', 'Active']
    
    # TODO: Replace these performance scores with your actual department performance metrics
    # Realistic performance scores based on department type
    performance_scores = [92.5, 78.3, 85.7, 89.1, 81.4]
    
    return pd.DataFrame({
        'dept_name': departments,
        'performance_score': performance_scores,
        'status': statuses
    })

def generate_priority_tasks():
    """Generate realistic priority tasks"""
    # TODO: Replace these with your organization's actual priority tasks
    tasks = [
        'Complete road repair in Zone 3 - Main Market Area',
        'Address water supply issues in Ward 12 - Residential Complex',
        'Finalize budget allocation for Q3 infrastructure projects',
        'Implement new waste collection system in Zone 7',
        'Upgrade street lighting in commercial districts'
    ]
    
    # TODO: Set appropriate priority levels for your tasks
    priorities = ['High', 'Medium', 'Low', 'High', 'Medium']
    
    # Color codes for priority levels - High: Red, Medium: Yellow, Low: Green
    colors = ['#F44336', '#FFC107', '#4CAF50', '#F44336', '#FFC107']
    
    return pd.DataFrame({
        'task_description': tasks,
        'priority_level': priorities,
        'color_code': colors
    })

def generate_kpi_metrics():
    """Generate realistic KPI metrics"""
    # TODO: Customize these metrics to match your organization's KPIs
    metrics = ['Revenue Collection', 'Citizen Satisfaction', 'Project Completion', 'Service Delivery']
    
    # TODO: Replace with your actual current performance values
    current_values = [87.3, 91.8, 76.5, 89.2]
    
    # TODO: Set appropriate target values for your KPIs
    target_values = [100, 100, 100, 100]
    
    data = {
        'metric_name': metrics,
        'current_value': current_values,
        'target_value': target_values,
        'achievement_percentage': [round((current/target)*100, 2) for current, target in zip(current_values, target_values)]
    }
    
    return pd.DataFrame(data)

# ============================================================================
# ENGINEERING DATA GENERATION
# ============================================================================

def generate_engineering_projects():
    """Generate realistic engineering projects data"""
    # TODO: Customize these project types to match your municipal corporation's engineering department
    project_types = ['roads', 'water', 'sewerage', 'lighting', 'maintenance']
    
    # TODO: Replace with your organization's actual project names or add more relevant projects
    project_names = [
        'Main Road Extension Phase 1', 'Water Pipeline Upgrade', 'Sewerage Treatment Plant', 
        'LED Street Light Installation', 'Municipal Building Renovation',
        'Bridge Construction - River Crossing', 'Drainage System Improvement',
        'Public Park Development', 'Traffic Signal Installation', 'Road Widening Project'
    ]
    
    # TODO: Update the number of zones to match your municipal corporation's structure
    zones = [f'Zone {i}' for i in range(1, 16)]
    
    data = []
    for i in range(25):  # Generate 25 projects
        project_type = random.choice(project_types)
        start_date = datetime.now() - timedelta(days=random.randint(30, 365))
        duration = random.randint(30, 180)
        end_date = start_date + timedelta(days=duration)
        
        # TODO: Adjust these budget ranges to match your organization's actual project budgets
        # Realistic budget and progress based on project type
        if project_type == 'roads':
            budget = random.randint(2000000, 8000000)  # TODO: Update road project budget range
            progress = random.randint(60, 95)
        elif project_type == 'water':
            budget = random.randint(1500000, 5000000)  # TODO: Update water project budget range
            progress = random.randint(70, 90)
        elif project_type == 'sewerage':
            budget = random.randint(3000000, 10000000)  # TODO: Update sewerage project budget range
            progress = random.randint(50, 85)
        else:
            budget = random.randint(500000, 3000000)  # TODO: Update other project types budget range
            progress = random.randint(75, 95)
        
        spent = int(budget * (progress / 100) * random.uniform(0.8, 1.1))
        
        status_options = ['In Progress', 'Completed', 'On Hold', 'Planning']
        status_weights = [0.6, 0.25, 0.1, 0.05]  # Most projects are in progress
        status = random.choices(status_options, weights=status_weights)[0]
        
        data.append({
            'project_id': i + 1,
            'project_name': random.choice(project_names),
            'project_type': project_type,
            'zone': random.choice(zones),
            'start_date': start_date,
            'end_date': end_date,
            'budget_allocated': budget,
            'budget_spent': spent,
            'completion_percentage': progress,
            'status': status
        })
    
    return pd.DataFrame(data)

# ============================================================================
# PROPERTY TAX DATA GENERATION
# ============================================================================

def generate_property_tax_data(start_date=None, end_date=None):
    """Generate realistic property tax data"""
    # TODO: Update the number of zones to match your municipal corporation's structure
    zones = [f'Zone {i}' for i in range(1, 16)]
    
    # TODO: Customize payment modes available in your tax collection system
    payment_modes = ['CASH', 'ONLINE', 'CHEQUE', 'CARD']
    
    # TODO: Update property usage types according to your municipal corporation's classification
    usage_types = ['RESIDENTIAL', 'COMMERCIAL', 'INDUSTRIAL', 'INSTITUTIONAL']
    
    # Generate daily collection data for the last 6 months
    if start_date is None:
        start_date = datetime.now() - timedelta(days=180)
    else:
        start_date = parse_date_safely(start_date)
    
    if end_date is None:
        end_date = datetime.now()
    else:
        end_date = parse_date_safely(end_date)
    
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    data = []
    for date in dates:
        # Weekend effect on collections
        weekend_factor = 0.7 if date.weekday() >= 5 else 1.0
        
        # Monthly cycle effect
        month_factor = 1.2 if date.day <= 15 else 0.8  # Higher collections early month
        
        # TODO: Adjust the base collection range to match your organization's actual tax collection amounts
        base_collection = random.randint(800000, 1500000) * weekend_factor * month_factor
        
        for zone in zones:
            zone_factor = random.uniform(0.8, 1.2)
            collection = int(base_collection * zone_factor)
            
            data.append({
                'date': date,
                'zone': zone,
                'collection_amount': collection,
                'payment_mode': random.choice(payment_modes),
                'usage_type': random.choice(usage_types),
                'properties_assessed': random.randint(50, 200),
                'properties_collected': random.randint(30, 150)
            })
    
    return pd.DataFrame(data)

# ============================================================================
# HEALTH & SANITATION DATA GENERATION
# ============================================================================

def generate_health_sanitation_data(start_date=None, end_date=None):
    """Generate realistic health & sanitation data"""
    # TODO: Update the number of zones to match your municipal corporation's structure
    zones = [f'Zone {i}' for i in range(1, 16)]
    
    # TODO: Customize service types to match your health and sanitation department's activities
    service_types = ['Waste Collection', 'Health Camps', 'Sanitation Inspection', 'Disease Control']
    
    # Generate daily data for the last 3 months
    if start_date is None:
        start_date = datetime.now() - timedelta(days=90)
    else:
        start_date = parse_date_safely(start_date)
    
    if end_date is None:
        end_date = datetime.now()
    else:
        end_date = parse_date_safely(end_date)
    
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    data = []
    for date in dates:
        for zone in zones:
            # TODO: Adjust these ranges to match your organization's actual waste collection metrics
            # Waste collection data
            waste_collected = random.randint(300, 800)  # tons - adjust based on your zone sizes
            vehicles_deployed = random.randint(8, 15)  # adjust based on your fleet size
            
            # TODO: Customize health camp frequency and participation based on your actual programs
            # Health camp data (less frequent)
            if date.weekday() == 0 and random.random() < 0.3:  # Monday, 30% chance - adjust frequency as needed
                health_camps = random.randint(1, 3)  # adjust number of camps based on your capacity
                participants = random.randint(50, 150)  # adjust based on typical attendance
            else:
                health_camps = 0
                participants = 0
            
            # TODO: Adjust sanitation scoring system to match your department's evaluation criteria
            # Sanitation score (daily variation)
            base_score = 85  # TODO: Set this to your average sanitation score
            daily_variation = random.uniform(-5, 5)  # adjust variation range as needed
            sanitation_score = max(70, min(100, base_score + daily_variation))
            
            data.append({
                'date': date,
                'zone': zone,
                'waste_collected_tons': waste_collected,
                'vehicles_deployed': vehicles_deployed,
                'health_camps_conducted': health_camps,
                'camp_participants': participants,
                'sanitation_score': round(sanitation_score, 1),
                'staff_attendance': random.randint(85, 98),
                'service_type': random.choice(service_types)
            })
    
    return pd.DataFrame(data)

# ============================================================================
# DATABASE INTERFACE FUNCTIONS
# ============================================================================

def fetch_administrative_data():
    """Fetch administrative overview data"""
    if USE_GENERATED_DATA:
        return generate_administrative_data()
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            COUNT(DISTINCT zone_id) as total_zones,
            COUNT(DISTINCT ward_id) as total_wards,
            COUNT(DISTINCT staff_id) as total_staff
        FROM zones z
        LEFT JOIN wards w ON z.zone_id = w.zone_id
        LEFT JOIN staff s ON w.ward_id = s.ward_id
        """
        return pd.read_sql(query, conn)
    except Exception as e:
        print(f"Error fetching administrative data: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_service_trends(start_date, end_date):
    """Fetch citizen services and grievances data"""
    if USE_GENERATED_DATA:
        return generate_service_trends(start_date, end_date)
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            DATE_FORMAT(service_date, '%b') as month,
            COUNT(CASE WHEN service_type = 'general' THEN 1 END) as services_delivered,
            COUNT(CASE WHEN service_type = 'grievance' THEN 1 END) as grievances_resolved
        FROM citizen_services
        WHERE service_date BETWEEN %s AND %s
        GROUP BY DATE_FORMAT(service_date, '%b')
        ORDER BY service_date
        """
        return pd.read_sql(query, conn, params=[start_date, end_date])
    except Exception as e:
        print(f"Error fetching service trends: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_department_performance():
    """Fetch department performance data"""
    if USE_GENERATED_DATA:
        return generate_department_performance()
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            dept_name,
            performance_score,
            status
        FROM department_performance
        ORDER BY performance_score DESC
        """
        return pd.read_sql(query, conn)
    except Exception as e:
        print(f"Error fetching department performance: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_priority_tasks():
    """Fetch priority tasks data"""
    if USE_GENERATED_DATA:
        return generate_priority_tasks()
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            task_description,
            priority_level,
            color_code
        FROM priority_tasks
        ORDER BY 
            CASE priority_level 
                WHEN 'High' THEN 1 
                WHEN 'Medium' THEN 2 
                WHEN 'Low' THEN 3 
            END
        """
        return pd.read_sql(query, conn)
    except Exception as e:
        print(f"Error fetching priority tasks: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_kpi_metrics():
    """Fetch KPI metrics data"""
    if USE_GENERATED_DATA:
        return generate_kpi_metrics()
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            metric_name,
            current_value,
            target_value,
            achievement_percentage
        FROM kpi_metrics
        ORDER BY achievement_percentage DESC
        """
        return pd.read_sql(query, conn)
    except Exception as e:
        print(f"Error fetching KPI metrics: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_engineering_projects(project_type='all', start_date=None, end_date=None):
    """Fetch engineering projects data"""
    if USE_GENERATED_DATA:
        return generate_engineering_projects()
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            project_id,
            project_name,
            project_type,
            zone,
            start_date,
            end_date,
            budget_allocated,
            budget_spent,
            completion_percentage,
            status
        FROM engineering_projects
        WHERE 1=1
        """
        params = []
        
        if project_type != 'all':
            query += " AND project_type = %s"
            params.append(project_type)
        
        if start_date:
            query += " AND start_date >= %s"
            params.append(start_date)
        
        if end_date:
            query += " AND end_date <= %s"
            params.append(end_date)
        
        query += " ORDER BY start_date DESC"
        
        return pd.read_sql(query, conn, params=params)
    except Exception as e:
        print(f"Error fetching engineering projects: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_property_tax_data(zone='all', payment_mode='all', start_date=None, end_date=None):
    """Fetch property tax data"""
    if USE_GENERATED_DATA:
        return generate_property_tax_data(start_date, end_date)
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            date,
            zone,
            collection_amount,
            payment_mode,
            usage_type,
            properties_assessed,
            properties_collected
        FROM property_tax_collections
        WHERE 1=1
        """
        params = []
        
        if zone != 'all':
            query += " AND zone = %s"
            params.append(zone)
        
        if payment_mode != 'all':
            query += " AND payment_mode = %s"
            params.append(payment_mode)
        
        if start_date:
            query += " AND date >= %s"
            params.append(start_date)
        
        if end_date:
            query += " AND date <= %s"
            params.append(end_date)
        
        query += " ORDER BY date DESC"
        
        return pd.read_sql(query, conn, params=params)
    except Exception as e:
        print(f"Error fetching property tax data: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()

def fetch_health_sanitation_data(zone='all', service_type='all', start_date=None, end_date=None):
    """Fetch health & sanitation data"""
    if USE_GENERATED_DATA:
        return generate_health_sanitation_data(start_date, end_date)
    
    conn = get_database_connection()
    if conn is None:
        return None

    try:
        query = """
        SELECT 
            date,
            zone,
            waste_collected_tons,
            vehicles_deployed,
            health_camps_conducted,
            camp_participants,
            sanitation_score,
            staff_attendance,
            service_type
        FROM health_sanitation_data
        WHERE 1=1
        """
        params = []
        
        if zone != 'all':
            query += " AND zone = %s"
            params.append(zone)
        
        if service_type != 'all':
            query += " AND service_type = %s"
            params.append(service_type)
        
        if start_date:
            query += " AND date >= %s"
            params.append(start_date)
        
        if end_date:
            query += " AND date <= %s"
            params.append(end_date)
        
        query += " ORDER BY date DESC"
        
        return pd.read_sql(query, conn, params=params)
    except Exception as e:
        print(f"Error fetching health & sanitation data: {e}")
        return None
    finally:
        if conn and hasattr(conn, 'is_connected') and conn.is_connected():
            conn.close()
