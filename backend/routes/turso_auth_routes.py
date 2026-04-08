from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from jwt_utils import generate_token
from datetime import datetime

turso_auth_bp = Blueprint("turso_auth", __name__)

@turso_auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    name     = data.get("name")
    email    = data.get("email")
    password = data.get("password")

    if not all([name, email, password]):
        return jsonify({"message": "All fields are required"}), 400

    # Check existing
    result = execute("SELECT id FROM users WHERE email = ?", [email])
    if result.rows:
        return jsonify({"message": "Email already exists"}), 400

    hashed = generate_password_hash(password)
    result = execute(
        "INSERT INTO users (name, email, password, role, created_at) VALUES (?, ?, ?, ?, ?)",
        [name, email, hashed, "user", datetime.now().isoformat()]
    )
    return jsonify({"message": "User registered successfully", "user_id": result.last_insert_rowid}), 201


@turso_auth_bp.route("/login", methods=["POST"])
def login():
    data     = request.get_json()
    email    = data.get("email")
    password = data.get("password")

    if not all([email, password]):
        return jsonify({"message": "Email and password are required"}), 400

    result = execute("SELECT * FROM users WHERE email = ?", [email])
    if not result.rows:
        return jsonify({"message": "Invalid credentials"}), 401

    row = result.rows[0]
    cols = list(result.columns)
    user = dict(zip(cols, row))

    if not check_password_hash(user["password"], password):
        return jsonify({"message": "Invalid credentials"}), 401

    token = generate_token({"id": user["id"], "name": user["name"], "role": user.get("role", "user")})
    return jsonify({
        "message": "Login successful",
        "token":   token,
        "name":    user["name"],
        "role":    user.get("role", "user")
    }), 200
