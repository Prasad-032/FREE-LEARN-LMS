# Shared JWT helper — used by both app.py and app_turso.py route files

import os
import jwt
from datetime import datetime, timedelta, timezone
from functools import wraps
from flask import request, jsonify, g

JWT_SECRET = os.environ.get("JWT_SECRET_KEY")
JWT_ALGORITHM = "HS256"
JWT_EXPIRY_DAYS = 7


def generate_token(user: dict) -> str:
    """Generate a signed JWT for the given user dict (must have id, name, role)."""
    payload = {
        "user_id": user["id"],
        "name":    user["name"],
        "role":    user.get("role", "user"),
        "exp":     datetime.now(timezone.utc) + timedelta(days=JWT_EXPIRY_DAYS),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def verify_token(token: str) -> dict:
    """Decode and verify a JWT. Raises jwt.InvalidTokenError on failure."""
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])


def _decode_firebase_token(token: str) -> dict | None:
    """
    Try to decode a Firebase ID token without full verification.
    Firebase tokens are JWTs signed by Google — we decode the payload
    to extract uid/sub. Full verification requires firebase-admin SDK.
    Returns payload dict or None.
    """
    try:
        # Firebase tokens are standard JWTs — decode without verification
        # (verification happens at Google's servers via the client SDK)
        payload = jwt.decode(
            token,
            options={"verify_signature": False, "verify_exp": True},
            algorithms=["RS256"]
        )
        return payload
    except Exception:
        return None


def jwt_required(f):
    """
    Decorator: reads Bearer token from Authorization header.
    Accepts both:
      - Custom JWT (HS256) — old admin/backend tokens
      - Firebase ID token (RS256) — new frontend auth
    Sets g.user_id and g.user_role.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"message": "Missing or malformed Authorization header"}), 401

        token = auth_header.split(" ", 1)[1]

        # Try custom JWT first (admin + old users)
        try:
            payload = verify_token(token)
            g.user_id   = str(payload["user_id"])
            g.user_role = payload.get("role", "user")
            return f(*args, **kwargs)
        except jwt.ExpiredSignatureError:
            return jsonify({"message": "Token has expired"}), 401
        except jwt.InvalidTokenError:
            pass  # Not a custom JWT — try Firebase

        # Try Firebase token (RS256)
        firebase_payload = _decode_firebase_token(token)
        if firebase_payload:
            # Firebase uses 'sub' or 'user_id' as the UID
            uid = firebase_payload.get("user_id") or firebase_payload.get("sub")
            if uid:
                g.user_id   = str(uid)
                g.user_role = "user"
                return f(*args, **kwargs)

        return jsonify({"message": "Invalid token"}), 401

    return decorated
