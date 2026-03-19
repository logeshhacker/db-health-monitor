# health_checks.py — All SQL health check queries

import pandas as pd
from db_connector import get_connection, close_connection

def check_open_incidents():
    """Check how many incidents are still OPEN"""
    conn = get_connection()
    query = """
        SELECT 
            severity,
            COUNT(*) as count,
            MIN(created_at) as oldest_incident
        FROM incident_log
        WHERE status = 'OPEN'
        GROUP BY severity
        ORDER BY severity
    """
    df = pd.read_sql(query, conn)
    close_connection(conn)
    return df

def check_failed_jobs():
    """Check for failed scheduled jobs"""
    conn = get_connection()
    query = """
        SELECT 
            job_name,
            run_status,
            run_time,
            duration_seconds
        FROM job_run_log
        WHERE run_status = 'FAILED'
        ORDER BY run_time DESC
    """
    df = pd.read_sql(query, conn)
    close_connection(conn)
    return df

def check_data_quality():
    """Check for NULL or invalid records"""
    conn = get_connection()
    query = """
        SELECT 
            emp_id,
            emp_name,
            department,
            'NULL Salary' as issue_type
        FROM employees
        WHERE salary IS NULL OR salary <= 0
    """
    df = pd.read_sql(query, conn)
    close_connection(conn)
    return df

def check_table_summary():
    """Get overview of all tables"""
    conn = get_connection()
    query = """
        SELECT 
            table_name,
            table_rows as estimated_rows,
            ROUND((data_length+index_length)/1024,2) as size_kb
        FROM information_schema.tables
        WHERE table_schema = 'health_monitor_db'
    """
    df = pd.read_sql(query, conn)
    close_connection(conn)
    return df

def run_all_checks():
    """Run all health checks and return results"""
    print("\n🔍 Running all health checks...")
    results = {
        "open_incidents": check_open_incidents(),
        "failed_jobs":    check_failed_jobs(),
        "data_quality":   check_data_quality(),
        "table_summary":  check_table_summary()
    }
    print("✅ All checks completed!\n")
    return results

# Test when file runs directly
if __name__ == "__main__":
    results = run_all_checks()
    print("=== OPEN INCIDENTS ===")
    print(results['open_incidents'])
    print("\n=== FAILED JOBS ===")
    print(results['failed_jobs'])
    print("\n=== DATA QUALITY ===")
    print(results['data_quality'])
    print("\n=== TABLE SUMMARY ===")
    print(results['table_summary'])
