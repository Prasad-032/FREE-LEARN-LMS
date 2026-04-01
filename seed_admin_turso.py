"""
Run this once to insert the super admin user into Turso DB.
Usage: python seed_admin_turso.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from turso_models import execute

ADMIN_EMAIL    = "admin@freelearmlms.com"
ADMIN_PASSWORD = "@#kill4850*))#%"   # plain text — admin_routes.py compares plain text
ADMIN_NAME     = "Super Admin"
ADMIN_ROLE     = "super_admin"

# Check if already exists
result = execute("SELECT id FROM users WHERE email = ?", [ADMIN_EMAIL])
if result.rows:
    print(f"Admin already exists with id: {result.rows[0][0]}")
else:
    execute(
        "INSERT INTO users (name, email, password, role, created_at) VALUES (?, ?, ?, ?, datetime('now'))",
        [ADMIN_NAME, ADMIN_EMAIL, ADMIN_PASSWORD, ADMIN_ROLE]
    )
    result2 = execute("SELECT id FROM users WHERE email = ?", [ADMIN_EMAIL])
    print(f"Admin created successfully. ID: {result2.rows[0][0]}")
