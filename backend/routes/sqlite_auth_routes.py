from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sys
import os
import secrets
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection
from jwt_utils import generate_token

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


# ── Email helper ──────────────────────────────────────────────
def send_reset_email(to_email, reset_link):
    mail_user = os.environ.get("MAIL_USERNAME")
    mail_pass = os.environ.get("MAIL_PASSWORD")
    app_name  = "FreeLearn LMS"
    app_url   = os.environ.get("APP_URL", "https://freelearn-lms.onrender.com")

    if not mail_user or not mail_pass:
        # Dev fallback — just print the link
        print(f"[DEV] Password reset link for {to_email}: {reset_link}")
        return True

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Reset your {app_name} password"
    msg["From"]    = f"{app_name} <{mail_user}>"
    msg["To"]      = to_email

    html = f"""
    <div style="font-family:Inter,sans-serif;max-width:520px;margin:0 auto;padding:32px 24px;background:#f8f9fa;border-radius:12px;">
      <div style="text-align:center;margin-bottom:28px;">
        <div style="display:inline-block;background:#4318FF;color:#fff;font-weight:700;font-size:18px;
          padding:10px 20px;border-radius:8px;">{app_name}</div>
      </div>
      <h2 style="color:#111827;font-size:22px;margin-bottom:12px;">Reset your password</h2>
      <p style="color:#6b7280;font-size:15px;line-height:1.6;margin-bottom:28px;">
        We received a request to reset your password. Click the button below —
        this link expires in <strong>1 hour</strong>.
      </p>
      <div style="text-align:center;margin-bottom:28px;">
        <a href="{reset_link}" style="background:#4318FF;color:#fff;padding:14px 36px;
          border-radius:10px;font-weight:700;font-size:15px;text-decoration:none;display:inline-block;">
          Reset Password
        </a>
      </div>
      <p style="color:#9ca3af;font-size:13px;line-height:1.6;">
        If you didn't request this, you can safely ignore this email.<br>
        Link: <a href="{reset_link}" style="color:#4318FF;">{reset_link}</a>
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
@sqlite_auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    # Ensure table exists (safe to call multiple times)
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS password_reset_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token TEXT UNIQUE NOT NULL,
            expires_at TEXT NOT NULL,
            used INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    conn.commit()
    conn.close()
    data  = request.get_json()
    email = (data.get("email") or "").strip().lower()

    if not email:
        return jsonify({"message": "Email is required"}), 400

    conn   = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM users WHERE LOWER(email) = ?", (email,))
    user = cursor.fetchone()

    # Always return success to prevent email enumeration
    if not user:
        conn.close()
        return jsonify({"message": "If that email exists, a reset link has been sent."}), 200

    # Invalidate any existing unused tokens for this user
    cursor.execute(
        "UPDATE password_reset_tokens SET used = 1 WHERE user_id = ? AND used = 0",
        (user["id"],)
    )

    token      = secrets.token_urlsafe(32)
    expires_at = (datetime.utcnow() + timedelta(hours=1)).isoformat()

    cursor.execute(
        "INSERT INTO password_reset_tokens (user_id, token, expires_at) VALUES (?, ?, ?)",
        (user["id"], token, expires_at)
    )
    conn.commit()
    conn.close()

    app_url    = os.environ.get("APP_URL", "https://freelearn-lms.onrender.com")
    reset_link = f"{app_url}/reset-password.html?token={token}"
    send_reset_email(email, reset_link)

    return jsonify({"message": "If that email exists, a reset link has been sent."}), 200


# ── Reset Password ────────────────────────────────────────────
@sqlite_auth_bp.route("/reset-password", methods=["POST"])
def reset_password():
    data     = request.get_json()
    token    = (data.get("token") or "").strip()
    password = data.get("password") or ""

    if not token or not password:
        return jsonify({"message": "Token and new password are required"}), 400

    if len(password) < 6:
        return jsonify({"message": "Password must be at least 6 characters"}), 400

    conn   = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM password_reset_tokens WHERE token = ? AND used = 0",
        (token,)
    )
    row = cursor.fetchone()

    if not row:
        conn.close()
        return jsonify({"message": "Invalid or expired reset link"}), 400

    if datetime.utcnow() > datetime.fromisoformat(row["expires_at"]):
        conn.close()
        return jsonify({"message": "Reset link has expired. Please request a new one."}), 400

    hashed = generate_password_hash(password)
    cursor.execute("UPDATE users SET password = ? WHERE id = ?", (hashed, row["user_id"]))
    cursor.execute("UPDATE password_reset_tokens SET used = 1 WHERE id = ?", (row["id"],))
    conn.commit()
    conn.close()

    return jsonify({"message": "Password updated successfully"}), 200
