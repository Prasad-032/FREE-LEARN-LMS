"""
Database Migration: Add role field to users table
This script safely adds a 'role' column to the existing users table
"""
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "database.db")

def migrate_add_role():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print("Starting migration: Adding 'role' field to users table...")
    
    try:
        # Check if role column already exists
        cursor.execute("PRAGMA table_info(users)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'role' in columns:
            print("✓ Role column already exists. Skipping migration.")
        else:
            # Add role column with default value 'user'
            cursor.execute("""
                ALTER TABLE users 
                ADD COLUMN role TEXT DEFAULT 'user'
            """)
            print("✓ Role column added successfully")
            
            # Create a super admin account if it doesn't exist
            cursor.execute("""
                SELECT id FROM users WHERE email = 'admin@freelearmlms.com'
            """)
            admin_exists = cursor.fetchone()
            
            if not admin_exists:
                from datetime import datetime
                cursor.execute("""
                    INSERT INTO users (name, email, password, role, created_at)
                    VALUES (?, ?, ?, ?, ?)
                """, ('Super Admin', 'admin@freelearmlms.com', 'Admin@123', 'admin', datetime.now().isoformat()))
                print("✓ Super Admin account created")
            else:
                # Update existing admin account to have admin role
                cursor.execute("""
                    UPDATE users 
                    SET role = 'admin' 
                    WHERE email = 'admin@freelearmlms.com'
                """)
                print("✓ Existing admin account updated with admin role")
        
        conn.commit()
        print("\n✅ Migration completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_add_role()
