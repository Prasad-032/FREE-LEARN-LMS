from flask import Flask, send_from_directory, redirect
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import sys, os

if not os.environ.get("JWT_SECRET_KEY"):
    raise RuntimeError("JWT_SECRET_KEY environment variable is not set. Refusing to start.")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from turso_models import create_tables
from routes.turso_auth_routes import turso_auth_bp
from routes.turso_course_routes import turso_course_bp
from routes.turso_certificate_routes import turso_certificate_bp
from routes.admin_routes import admin_bp
from routes.turso_activity_routes import turso_activity_bp
from routes.turso_streak_routes import turso_streak_bp

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
CORS(app)

# Ensure tables exist on every startup (safe — uses CREATE IF NOT EXISTS)
create_tables()

# ── Rate limiting ──────────────────────────────────────────────────────────────
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["300 per day", "60 per hour"],
    storage_uri="memory://"
)

# ── Security headers ───────────────────────────────────────────────────────────
@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    return response

app.register_blueprint(turso_auth_bp,        url_prefix="/auth")
app.register_blueprint(turso_course_bp,      url_prefix="/courses")
app.register_blueprint(turso_certificate_bp, url_prefix="/certificates")
app.register_blueprint(admin_bp,             url_prefix="/admin")
app.register_blueprint(turso_activity_bp,    url_prefix="/activity")
app.register_blueprint(turso_streak_bp,      url_prefix="/streaks")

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
    print("Connecting to Turso database...")
    create_tables()
    print("Starting Flask server...")
    port  = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV") != "production"
    app.run(host="0.0.0.0", port=port, debug=debug)