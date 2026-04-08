from flask import Flask, send_from_directory
from flask_cors import CORS
import sys
import os

if not os.environ.get("JWT_SECRET_KEY"):
    raise RuntimeError("JWT_SECRET_KEY environment variable is not set. Refusing to start.")

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import create_tables
from routes.sqlite_auth_routes import sqlite_auth_bp
from routes.sqlite_course_routes import sqlite_course_bp
from routes.sqlite_certificate_routes import sqlite_certificate_bp
from routes.admin_routes import admin_bp
from routes.sqlite_activity_routes import sqlite_activity_bp
from routes.sqlite_streak_routes import sqlite_streak_bp


FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')

CORS(app)

app.register_blueprint(sqlite_auth_bp, url_prefix="/auth")
app.register_blueprint(sqlite_course_bp, url_prefix="/courses")
app.register_blueprint(sqlite_certificate_bp, url_prefix="/certificates")
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(sqlite_activity_bp, url_prefix="/activity")
app.register_blueprint(sqlite_streak_bp, url_prefix="/streaks")

@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, 'landing.html')

@app.route("/profile/<user_id>")
def public_profile(user_id):
    from flask import redirect
    return redirect(f"/profile.html?id={user_id}")

@app.route("/<path:path>")
def serve_frontend(path):
    file_path = os.path.join(FRONTEND_DIR, path)
    if os.path.exists(file_path):
        return send_from_directory(FRONTEND_DIR, path)
    return send_from_directory(FRONTEND_DIR, 'index.html')

if __name__ == "__main__":
    print("Initializing SQLite database...")
    create_tables()
    print("Starting Flask server...")
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV") != "production"
    app.run(host="0.0.0.0", port=port, debug=debug)