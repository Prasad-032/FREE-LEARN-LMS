"""
Admin Routes - Super Admin Management APIs
All routes require admin role verification
"""
from flask import Blueprint, request, jsonify
import sys
import os
from datetime import datetime
from functools import wraps
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection

admin_bp = Blueprint("admin", __name__)

# Admin authentication decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Get user_id from request (could be from headers, session, etc.)
        user_id = request.headers.get('X-User-ID') or request.args.get('admin_id')
        
        if not user_id:
            return jsonify({"error": "Unauthorized - No user ID provided"}), 401
        
        # Special case for hardcoded super_admin
        if user_id == 'super_admin':
            return f(*args, **kwargs)
        
        # Verify user is admin in database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT role FROM users WHERE id = ? OR email = ?", (user_id, user_id))
        user = cursor.fetchone()
        conn.close()
        
        if not user or user['role'] != 'admin':
            return jsonify({"error": "Forbidden - Admin access required"}), 403
        
        return f(*args, **kwargs)
    return decorated_function

# Admin Login
@admin_bp.route("/login", methods=["POST"])
def admin_login():
    data = request.json
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT id, name, email, role 
        FROM users 
        WHERE email = ? AND password = ? AND role = 'admin'
    """, (email, password))
    
    admin = cursor.fetchone()
    conn.close()
    
    if admin:
        return jsonify({
            "success": True,
            "admin_id": admin['id'],
            "name": admin['name'],
            "email": admin['email'],
            "role": admin['role']
        }), 200
    else:
        return jsonify({"error": "Invalid admin credentials"}), 401

# Get Platform Statistics
@admin_bp.route("/stats", methods=["GET"])
@admin_required
def get_stats():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Total users
        cursor.execute("SELECT COUNT(*) as count FROM users WHERE role = 'user'")
        total_users = cursor.fetchone()['count']
        
        # Active users (users with at least one course)
        # Need to handle both INTEGER and TEXT user_id types
        cursor.execute("""
            SELECT COUNT(DISTINCT 
                CASE 
                    WHEN CAST(user_id AS TEXT) IN (SELECT CAST(id AS TEXT) FROM users WHERE role = 'user')
                    THEN user_id 
                END
            ) as count 
            FROM courses
        """)
        active_users_result = cursor.fetchone()['count']
        active_users = active_users_result if active_users_result else 0
        
        # Total courses
        cursor.execute("SELECT COUNT(*) as count FROM courses")
        total_courses = cursor.fetchone()['count']
        
        # Total chapters (sum of total_lessons from all courses)
        cursor.execute("SELECT SUM(total_lessons) as count FROM courses")
        total_chapters = cursor.fetchone()['count'] or 0
        
        # Total certificates
        cursor.execute("SELECT COUNT(*) as count FROM certificates")
        total_certificates = cursor.fetchone()['count']
        
        # Disabled users (we'll add a status field later, for now return 0)
        disabled_users = 0
        
        conn.close()
        
        return jsonify({
            "total_users": total_users,
            "active_users": active_users,
            "disabled_users": disabled_users,
            "total_courses": total_courses,
            "total_chapters": total_chapters,
            "total_certificates": total_certificates
        }), 200
        
    except Exception as e:
        print(f"Error in get_stats: {str(e)}")
        print(traceback.format_exc())
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500

# Get All Users
@admin_bp.route("/users", methods=["GET"])
@admin_required
def get_all_users():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # First, get all users with role='user'
        cursor.execute("""
            SELECT 
                u.id,
                u.name,
                u.email,
                u.created_at,
                u.role
            FROM users u
            WHERE u.role = 'user'
            ORDER BY u.created_at DESC
        """)
        
        users = []
        for row in cursor.fetchall():
            user_id = str(row['id'])  # Convert to string for comparison
            
            # Count courses for this user (user_id is TEXT in courses table)
            cursor.execute("""
                SELECT COUNT(*) as count 
                FROM courses 
                WHERE user_id = ? OR user_id = ?
            """, (user_id, row['id']))
            courses_count = cursor.fetchone()['count']
            
            # Count certificates for this user (user_id is TEXT in certificates table)
            cursor.execute("""
                SELECT COUNT(*) as count 
                FROM certificates 
                WHERE user_id = ? OR user_id = ?
            """, (user_id, row['id']))
            certificates_count = cursor.fetchone()['count']
            
            users.append({
                "id": row['id'],
                "name": row['name'],
                "email": row['email'],
                "created_at": row['created_at'],
                "courses_count": courses_count,
                "certificates_count": certificates_count,
                "status": "active"  # Default for now
            })
        
        conn.close()
        
        return jsonify({"users": users}), 200
        
    except Exception as e:
        print(f"Error in get_all_users: {str(e)}")
        print(traceback.format_exc())
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500

# Get User Details
@admin_bp.route("/users/<user_id>", methods=["GET"])
@admin_required
def get_user_details(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # User info
    cursor.execute("""
        SELECT id, name, email, created_at, role
        FROM users
        WHERE id = ?
    """, (user_id,))
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    
    # Convert user_id to string for comparison with TEXT fields
    user_id_str = str(user_id)
    
    # User's courses (user_id is TEXT in courses table)
    cursor.execute("""
        SELECT id, title, platform, status, completed_lessons, total_lessons, created_at
        FROM courses
        WHERE user_id = ? OR user_id = ?
        ORDER BY created_at DESC
    """, (user_id_str, user_id))
    courses = [dict(row) for row in cursor.fetchall()]
    
    # User's certificates (user_id is TEXT in certificates table)
    cursor.execute("""
        SELECT id, name, domain, uploaded_at
        FROM certificates
        WHERE user_id = ? OR user_id = ?
        ORDER BY uploaded_at DESC
    """, (user_id_str, user_id))
    certificates = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return jsonify({
        "user": dict(user),
        "courses": courses,
        "certificates": certificates
    }), 200

# Disable User (Future implementation)
@admin_bp.route("/users/<user_id>/disable", methods=["POST"])
@admin_required
def disable_user(user_id):
    # This will be implemented when we add status field to users table
    return jsonify({
        "message": "User disable functionality will be implemented in next update",
        "user_id": user_id
    }), 200

# Enable User (Future implementation)
@admin_bp.route("/users/<user_id>/enable", methods=["POST"])
@admin_required
def enable_user(user_id):
    # This will be implemented when we add status field to users table
    return jsonify({
        "message": "User enable functionality will be implemented in next update",
        "user_id": user_id
    }), 200

# Get All Courses (Admin View)
@admin_bp.route("/courses", methods=["GET"])
@admin_required
def get_all_courses():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            c.id,
            c.title,
            c.platform,
            c.link,
            c.status,
            c.total_lessons,
            c.completed_lessons,
            c.created_at,
            u.name as user_name,
            u.email as user_email
        FROM courses c
        JOIN users u ON c.user_id = u.id
        ORDER BY c.created_at DESC
        LIMIT 100
    """)
    
    courses = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify({"courses": courses}), 200
