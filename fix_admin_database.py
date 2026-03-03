"""
Complete Database Fix for Admin Module
This script ensures the database is properly set up for the admin module
"""
import sqlite3
import os
from datetime import datetime

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "backend", "database.db")

def fix_database():
    print("="*60)
    print("🔧 FreeLearn LMS - Admin Database Fix")
    print("="*60)
    
    # Check if database exists
    if not os.path.exists(DATABASE):
        print("\n❌ Database not found at:", DATABASE)
        print("\nPlease run the backend server first to create the database:")
        print("  cd backend")
        print("  python app.py")
        return False
    
    print(f"\n✓ Database found: {DATABASE}")
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    try:
        # Step 1: Check if users table exists
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='users'
        """)
        if not cursor.fetchone():
            print("\n❌ Users table not found!")
            print("Please run the backend server first to create tables.")
            return False
        
        print("✓ Users table exists")
        
        # Step 2: Check if role column exists
        cursor.execute("PRAGMA table_info(users)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'role' not in columns:
            print("\n⚙️  Adding 'role' column to users table...")
            cursor.execute("""
                ALTER TABLE users 
                ADD COLUMN role TEXT DEFAULT 'user'
            """)
            conn.commit()
            print("✓ Role column added successfully")
        else:
            print("✓ Role column already exists")
        
        # Step 3: Check for super admin account
        cursor.execute("""
            SELECT id, name, email, role FROM users 
            WHERE email = 'admin@freelearmlms.com'
        """)
        admin = cursor.fetchone()
        
        if not admin:
            print("\n⚙️  Creating Super Admin account...")
            cursor.execute("""
                INSERT INTO users (name, email, password, role, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, ('Super Admin', 'admin@freelearmlms.com', 'Admin@123', 'admin', datetime.now().isoformat()))
            conn.commit()
            print("✓ Super Admin account created")
            print("   Email: admin@freelearmlms.com")
            print("   Password: Admin@123")
        else:
            print(f"\n✓ Super Admin account exists (ID: {admin[0]})")
            
            # Make sure the role is 'admin'
            if admin[3] != 'admin':
                print("⚙️  Updating admin role...")
                cursor.execute("""
                    UPDATE users 
                    SET role = 'admin' 
                    WHERE email = 'admin@freelearmlms.com'
                """)
                conn.commit()
                print("✓ Admin role updated")
            else:
                print("✓ Admin role is correct")
        
        # Step 4: Show statistics
        print("\n" + "="*60)
        print("📊 Database Statistics")
        print("="*60)
        
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'user'")
        user_count = cursor.fetchone()[0]
        print(f"Total Users: {user_count}")
        
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'")
        admin_count = cursor.fetchone()[0]
        print(f"Total Admins: {admin_count}")
        
        cursor.execute("SELECT COUNT(*) FROM courses")
        course_count = cursor.fetchone()[0]
        print(f"Total Courses: {course_count}")
        
        cursor.execute("SELECT COUNT(*) FROM certificates")
        cert_count = cursor.fetchone()[0]
        print(f"Total Certificates: {cert_count}")
        
        print("\n" + "="*60)
        print("✅ Database is ready for admin module!")
        print("="*60)
        
        print("\n📝 Next Steps:")
        print("1. Make sure backend server is running:")
        print("   cd backend")
        print("   python app.py")
        print("\n2. Make sure frontend server is running:")
        print("   cd frontend")
        print("   python -m http.server 8000")
        print("\n3. Open browser and clear cache (Ctrl+Shift+R)")
        print("   http://localhost:8000/index.html")
        print("\n4. Click 'Super Admin Access' and login:")
        print("   Email: admin@freelearmlms.com")
        print("   Password: Admin@123")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        conn.rollback()
        return False
    finally:
        conn.close()

if __name__ == "__main__":
    success = fix_database()
    if not success:
        print("\n❌ Fix failed. Please check the errors above.")
        exit(1)
    else:
        print("\n🎉 All done! You can now use the admin dashboard.")
        exit(0)
