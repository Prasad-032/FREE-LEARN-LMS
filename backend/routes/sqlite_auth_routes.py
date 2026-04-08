from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection
from jwt_utils import generate_token
from datetime import datetime

sqlite_auth_bp = Blueprint("sqlite_auth", __name__)

@sqlite_auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"message":"All fields are required"}), 400
    
    hashed_password = generate_password_hash(password)

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password, role, created_at) VALUES(?,?,?,?,?)",
            (name, email, hashed_password, 'user', datetime.now())
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return jsonify({
            "message":"User registered successfully",
            "user_id": user_id
        }), 201

    except Exception as e:
        conn.close()
        return jsonify({"message":"Email already exists"}), 400


@sqlite_auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()

    if user and check_password_hash(user["password"], password):
        token = generate_token({"id": user["id"], "name": user["name"], "role": user["role"]})
        return jsonify({
            "message": "Login successful",
            "token": token,
            "name": user["name"],
            "role": user["role"]
        }), 200

    return jsonify({"message": "Invalid credentials"}), 401
