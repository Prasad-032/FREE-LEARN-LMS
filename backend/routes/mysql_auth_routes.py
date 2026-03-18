from flask import Blueprint, request, jsonify
import sys
import os
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mysql_models import get_db_connection, dict_cursor

mysql_auth_bp = Blueprint("mysql_auth", __name__)

@mysql_auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    
    if not all([name, email, password]):
        return jsonify({"message": "All fields are required"}), 400
    
    conn = get_db_connection()
    cursor = dict_cursor(conn)
    
    # Check if user already exists
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    existing_user = cursor.fetchone()
    
    if existing_user:
        cursor.close()
        conn.close()
        return jsonify({"message": "User already exists"}), 400
    
    # Insert new user
    cursor.execute(
        """
        INSERT INTO users (name, email, password, role, created_at)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (name, email, generate_password_hash(password), 'user', datetime.now())
    )
    
    conn.commit()
    user_id = cursor.lastrowid
    cursor.close()
    conn.close()
    
    return jsonify({
        "message": "User created successfully",
        "user_id": user_id,
        "name": name
    }), 201


@mysql_auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    
    email = data.get("email")
    password = data.get("password")
    
    if not all([email, password]):
        return jsonify({"message": "Email and password are required"}), 400
    
    conn = get_db_connection()
    cursor = dict_cursor(conn)
    
    cursor.execute(
        "SELECT * FROM users WHERE email = %s",
        (email,)
    )
    user = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if user and check_password_hash(user['password'], password):
        return jsonify({
            "message": "Login successful",
            "user_id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "role": user.get('role', 'user')
        }), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401
