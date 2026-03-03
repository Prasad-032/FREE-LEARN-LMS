import sys
sys.path.insert(0, 'backend')

from models import get_db_connection

# Fix certificates table schema
conn = get_db_connection()
cursor = conn.cursor()

print("Dropping old certificates table...")
cursor.execute("DROP TABLE IF EXISTS certificates")

print("Creating new certificates table with correct schema...")
cursor.execute("""
    CREATE TABLE certificates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        name TEXT NOT NULL,
        domain TEXT NOT NULL,
        file_path TEXT NOT NULL,
        uploaded_at TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
""")

conn.commit()
conn.close()

print("✓ Certificates table recreated successfully!")
print("\nNew schema:")
print("  - id (INTEGER, PRIMARY KEY)")
print("  - user_id (TEXT) - for Firebase UIDs")
print("  - name (TEXT) - certificate name")
print("  - domain (TEXT) - certificate domain/category")
print("  - file_path (TEXT) - path to PDF file")
print("  - uploaded_at (TEXT) - upload timestamp")
