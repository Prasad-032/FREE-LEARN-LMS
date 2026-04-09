"""
Firebase Admin SDK — verifies Firebase ID tokens sent from the frontend.
Install: pip install firebase-admin
Set env var: FIREBASE_CREDENTIALS_JSON = contents of your service account JSON
"""
import os
import json
from functools import wraps
from flask import request, jsonify, g

_initialized = False

try:
    import firebase_admin
    from firebase_admin import credentials, auth as firebase_auth
    FIREBASE_AVAILABLE = True
except ImportError:
    FIREBASE_AVAILABLE = False

def _init():
    global _initialized
    if _initialized or not FIREBASE_AVAILABLE:
        return
    cred_json = os.environ.get("FIREBASE_CREDENTIALS_JSON")
    if not cred_json:
        return
    cred_dict = json.loads(cred_json)
    cred = credentials.Certificate(cred_dict)
    firebase_admin.initialize_app(cred)
    _initialized = True


def verify_firebase_token(id_token: str) -> dict:
    """Verify a Firebase ID token and return the decoded payload."""
    _init()
    return firebase_auth.verify_id_token(id_token)


def firebase_required(f):
    """Decorator: reads Bearer token, verifies with Firebase, sets g.user_id and g.user_role."""
    @wraps(f)
    def decorated(*args, **kwargs):
        # Allow admin tokens (custom JWT) to pass through unchanged
        auth_provider = request.headers.get("X-Auth-Provider", "")
        auth_header   = request.headers.get("Authorization", "")

        if not auth_header.startswith("Bearer "):
            return jsonify({"message": "Missing Authorization header"}), 401

        token = auth_header.split(" ", 1)[1]

        # Admin users still use the old JWT — check for admin role header
        if auth_provider == "admin":
            from jwt_utils import verify_token
            import jwt
            try:
                payload    = verify_token(token)
                g.user_id  = str(payload["user_id"])
                g.user_role = payload.get("role", "user")
                return f(*args, **kwargs)
            except jwt.InvalidTokenError:
                return jsonify({"message": "Invalid admin token"}), 401

        # Regular users — verify Firebase token
        try:
            decoded    = verify_firebase_token(token)
            g.user_id  = decoded["uid"]          # Firebase UID
            g.user_role = "user"
            g.user_email = decoded.get("email", "")
        except Exception as e:
            return jsonify({"message": f"Invalid token: {str(e)}"}), 401

        return f(*args, **kwargs)
    return decorated
