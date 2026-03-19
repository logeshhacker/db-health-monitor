# db_connector.py — Handles database connection

import mysql.connector
from config import DB_CONFIG

def get_connection():
    """Create and return DB connection"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        print("✅ Database connected successfully")
        return conn
    except mysql.connector.Error as e:
        print(f"❌ Connection failed: {e}")
        return None

def close_connection(conn):
    """Close DB connection"""
    if conn:
        conn.close()
        print("🔒 Connection closed")

# Test connection when file runs directly
if __name__ == "__main__":
    conn = get_connection()
    close_connection(conn)