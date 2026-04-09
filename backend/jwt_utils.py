"""
Auth utilities — Firebase Admin SDK token verification.
All routes use Firebase ID tokens. No custom JWT for regular users.
"""
import os
import json
from functools import wraps
from flask import request, jsonify, g

_firebase_app = None

def _get_firebase_app():
    global _firebase_app
    if _firebase_app:
        return _firebase_app
    try:
        import firebase_admin
        from firebase_admin import credentials
        cred_json = os.environ.get("FIREBASE_CREDENTIALS_JSON")
        if not cred_json:
            raise RuntimeError("FIREBASE_CREDENTIALS_JSON not set")
        cred = credentials.Certificate(json.loads(cred_json))
        try:
            _firebase_app = firebase_admin.get_app()
        except ValueError:
            _firebase_app = firebase_admin.initialize_app(cred)
        return _firebase_app
    except Exception as e:
        print(f"[Firebase init error] {e}")
        return None


def verify_firebase_token(id_token):
    """Verify Firebase ID token and return decoded payload."""
    from firebase_admin import auth as firebase_auth
    _get_firebase_app()
    return firebase_auth.verify_id_token(id_token)


def firebase_required(f):
    """
    Decorator: verifies Firebase ID token from Authorization header.
    Sets g.user_id (Firebase UID) and g.user_role ('admin' or 'user').
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"message": "Missing Authorization header"}), 401

        token = auth_header.split(" ", 1)[1]

        try:
            decoded = verify_firebase_token(token)
            g.user_id   = decoded["uid"]
            g.user_role = decoded.get("role") or \
                          (decoded.get("admin") and "admin") or "user"
        except Exception as e:
            return jsonify({"message": f"Invalid token: {str(e)}"}), 401

        return f(*args, **kwargs)
    return decorated


def admin_firebase_required(f):
    """Decorator: same as firebase_required but also checks admin role."""
    @wraps(f)
    @firebase_required
    def decorated(*args, **kwargs):
        if g.user_role != "admin":
            return jsonify({"message": "Admin access required"}), 403
        return f(*args, **kwargs)
    return decorated


# Keep jwt_required as alias for firebase_required for backward compat
jwt_required = firebase_required
