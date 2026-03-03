import sys
sys.path.insert(0, 'backend')

from models import get_db_connection

# Test database connection and certificates table
conn = get_db_connection()
cursor = conn.cursor()

# Check if certificates table exists
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='certificates'")
table_exists = cursor.fetchone()
print(f"Certificates table exists: {table_exists is not None}")

if table_exists:
    # Get table schema
    cursor.execute("PRAGMA table_info(certificates)")
    columns = cursor.fetchall()
    print("\nTable schema:")
    for col in columns:
        print(f"  {col[1]} ({col[2]})")
    
    # Get all certificates
    cursor.execute("SELECT * FROM certificates")
    certificates = cursor.fetchall()
    print(f"\nTotal certificates in database: {len(certificates)}")
    
    if certificates:
        print("\nCertificates:")
        for cert in certificates:
            print(f"  ID: {cert[0]}, User: {cert[1]}, Name: {cert[2]}, Domain: {cert[3]}")
else:
    print("Certificates table does not exist! Run backend/models.py to create tables.")

conn.close()
