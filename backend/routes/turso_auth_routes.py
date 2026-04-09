"""
Auth Routes — Firebase handles login/signup.
This only stores/retrieves user profile data in Turso.
"""
from flask import Blueprint, request, jsonify, g
import sys, os, re
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from jwt_utils import firebase_required

turso_auth_bp = Blueprint("turso_auth", __name__)


def _valid_email(email):
    return bool(re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email or ''))


@turso_auth_bp.route("/profile", methods=["POST"])
@firebase_required
def upsert_profile():
    """
    Called after Firebase login to store/update display name and email in Turso.
    Frontend calls this once after login.
    """
    data  = request.get_json() or {}
    name  = (data.get("name") or "").strip()[:100]
    email = (data.get("email") or "").strip().lower()
    uid   = g.user_id

    existing = execute("SELECT uid FROM user_profiles WHERE uid = ?", [uid])
    if existing.rows:
        execute(
            "UPDATE user_profiles SET name = ?, email = ? WHERE uid = ?",
            [name, email, uid]
        )
    else:
        execute(
            "INSERT INTO user_profiles (uid, name, email, created_at) VALUES (?, ?, ?, ?)",
            [uid, name, email, datetime.now().isoformat()]
        )

    return jsonify({"message": "Profile saved", "uid": uid}), 200


@turso_auth_bp.route("/profile", methods=["GET"])
@firebase_required
def get_profile():
    result = execute("SELECT uid, name, email, created_at FROM user_profiles WHERE uid = ?", [g.user_id])
    if not result.rows:
        return jsonify({"uid": g.user_id, "name": None, "email": None}), 200
    row = dict(zip(result.columns, result.rows[0]))
    return jsonify(row), 200
