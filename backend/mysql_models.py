import mysql.connector
from mysql.connector import Error
import os

# MySQL Database Configuration
DB_CONFIG = {
    'host': '10.214.117.120',
    'port': 3306,  # Standard MySQL port
    'database': 'projectdb',
    'user': 'projectuser',
    'password': '1234',  # Replace with your actual password
    'auth_plugin': 'mysql_native_password'
}

def get_db_connection():
    """Create and return a MySQL database connection"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        raise

def dict_cursor(conn):
    """Return a cursor that returns results as dictionaries"""
    cursor = conn.cursor(dictionary=True)
    return cursor

def create_tables():
    """Create all required tables if they don't exist"""
    conn = get_db_connection()
    cursor = conn.cursor()

    print("Creating/updating tables in MySQL...")

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name TEXT NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role VARCHAR(50) DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create courses table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id VARCHAR(255),
            title TEXT,
            platform VARCHAR(255),
            link TEXT,
            total_lessons INT,
            completed_lessons INT DEFAULT 0,
            status VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create streaks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS streaks (
            user_id INT PRIMARY KEY,
            current_streak INT DEFAULT 0,
            longest_streak INT DEFAULT 0,
            last_activity_date DATE
        )
    """)

    # Create certificates table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS certificates (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id VARCHAR(255),
            name TEXT NOT NULL,
            domain TEXT NOT NULL,
            file_path TEXT NOT NULL,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

    print("Tables created/updated successfully in MySQL!")
