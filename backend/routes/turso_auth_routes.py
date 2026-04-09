from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sys, os, re, secrets, smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute, execute_many
from jwt_utils import generate_token

turso_auth_bp = Blueprint("turso_auth", __name__)


def _valid_email(email):
    return bool(re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email or ''))


@turso_auth_bp.route("/signup", methods=["POST"])
def signup():
    data     = request.get_json() or {}
    name     = (data.get("name") or "").strip()[:100]
    email    = (data.get("email") or "").strip()[:200].lower()
    password = data.get("password") or ""
    firebase_uid = (data.get("firebase_uid") or "").strip()

    if not all([name, email]):
        return jsonify({"message": "Name and email are required"}), 400
    if not _valid_email(email):
        return jsonify({"message": "Invalid email address"}), 400

    # Check if user already exists (by email or firebase_uid)
    existing = execute("SELECT id FROM users WHERE email = ?", [email])
    if existing.rows:
        # User exists — just return success (idempotent)
        return jsonify({"message": "User registered successfully", "user_id": existing.rows[0][0]}), 201

    # If Firebase UID provided, use it as user_id; otherwise hash password
    if firebase_uid:
        # Store Firebase UID as the user identifier
        result = execute(
            "INSERT INTO users (name, email, password, role, created_at) VALUES (?, ?, ?, ?, ?)",
            [name, email, firebase_uid, "user", datetime.now().isoformat()]
        )
    else:
        if len(password) < 6:
            return jsonify({"message": "Password must be at least 6 characters"}), 400
        hashed = generate_password_hash(password)
        result = execute(
            "INSERT INTO users (name, email, password, role, created_at) VALUES (?, ?, ?, ?, ?)",
            [name, email, hashed, "user", datetime.now().isoformat()]
        )
    return jsonify({"message": "User registered successfully", "user_id": result.last_insert_rowid}), 201


@turso_auth_bp.route("/login", methods=["POST"])
def login():
    data     = request.get_json() or {}
    email    = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not all([email, password]):
        return jsonify({"message": "Email and password are required"}), 400

    result = execute("SELECT * FROM users WHERE email = ?", [email])
    if not result.rows:
        return jsonify({"message": "Invalid credentials"}), 401

    row  = result.rows[0]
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


# ── Email helper ──────────────────────────────────────────────
def _send_reset_email(to_email, reset_link):
    mail_user = os.environ.get("MAIL_USERNAME")
    mail_pass = os.environ.get("MAIL_PASSWORD")
    app_name  = "FreeLearn LMS"

    if not mail_user or not mail_pass:
        print(f"[DEV] Reset link for {to_email}: {reset_link}")
        return True

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Reset your {app_name} password"
    msg["From"]    = f"{app_name} <{mail_user}>"
    msg["To"]      = to_email

    html = f"""
    <div style="font-family:Inter,sans-serif;max-width:520px;margin:0 auto;
      padding:32px 24px;background:#f8f9fa;border-radius:12px;">
      <div style="text-align:center;margin-bottom:24px;">
        <div style="display:inline-block;background:#4318FF;color:#fff;
          font-weight:700;font-size:18px;padding:10px 20px;border-radius:8px;">
          {app_name}
        </div>
      </div>
      <h2 style="color:#111827;font-size:22px;margin-bottom:12px;">Reset your password</h2>
      <p style="color:#6b7280;font-size:15px;line-height:1.6;margin-bottom:28px;">
        Click the button below to reset your password.
        This link expires in <strong>1 hour</strong>.
      </p>
      <div style="text-align:center;margin-bottom:28px;">
        <a href="{reset_link}"
          style="background:#4318FF;color:#fff;padding:14px 36px;border-radius:10px;
          font-weight:700;font-size:15px;text-decoration:none;display:inline-block;">
          Reset Password
        </a>
      </div>
      <p style="color:#9ca3af;font-size:13px;">
        If you didn't request this, ignore this email.<br>
        Or copy this link: {reset_link}
      </p>
    </div>
    """
    msg.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(mail_user, mail_pass)
            server.sendmail(mail_user, to_email, msg.as_string())
        return True
    except Exception as e:
        print(f"[EMAIL ERROR] {e}")
        return False


# ── Forgot Password ───────────────────────────────────────────
@turso_auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    data  = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()

    if not email:
        return jsonify({"message": "Email is required"}), 400

    result = execute("SELECT id, name FROM users WHERE email = ?", [email])

    # Always return 200 to prevent email enumeration
    if not result.rows:
        return jsonify({"message": "If that email exists, a reset link has been sent."}), 200

    cols = list(result.columns)
    user = dict(zip(cols, result.rows[0]))

    # Invalidate existing tokens
    execute(
        "UPDATE password_reset_tokens SET used = 1 WHERE user_id = ? AND used = 0",
        [user["id"]]
    )

    token      = secrets.token_urlsafe(32)
    expires_at = (datetime.utcnow() + timedelta(hours=1)).isoformat()

    execute(
        "INSERT INTO password_reset_tokens (user_id, token, expires_at, used) VALUES (?, ?, ?, 0)",
        [user["id"], token, expires_at]
    )

    app_url    = os.environ.get("APP_URL", "https://freelearn-lms.onrender.com")
    reset_link = f"{app_url}/reset-password.html?token={token}"
    _send_reset_email(email, reset_link)

    return jsonify({"message": "If that email exists, a reset link has been sent."}), 200


# ── Reset Password ────────────────────────────────────────────
@turso_auth_bp.route("/reset-password", methods=["POST"])
def reset_password():
    data     = request.get_json() or {}
    token    = (data.get("token") or "").strip()
    password = data.get("password") or ""

    if not token or not password:
        return jsonify({"message": "Token and new password are required"}), 400
    if len(password) < 6:
        return jsonify({"message": "Password must be at least 6 characters"}), 400

    result = execute(
        "SELECT * FROM password_reset_tokens WHERE token = ? AND used = 0",
        [token]
    )

    if not result.rows:
        return jsonify({"message": "Invalid or expired reset link"}), 400

    cols = list(result.columns)
    row  = dict(zip(cols, result.rows[0]))

    if datetime.utcnow() > datetime.fromisoformat(row["expires_at"]):
        return jsonify({"message": "Reset link has expired. Please request a new one."}), 400

    hashed = generate_password_hash(password)
    execute_many([
        ("UPDATE users SET password = ? WHERE id = ?",               [hashed, row["user_id"]]),
        ("UPDATE password_reset_tokens SET used = 1 WHERE id = ?",   [row["id"]]),
    ])

    return jsonify({"message": "Password updated successfully"}), 200
