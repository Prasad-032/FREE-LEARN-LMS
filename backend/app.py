from flask import Flask
from flask_cors import CORS
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import create_tables
from routes.sqlite_auth_routes import sqlite_auth_bp
from routes.sqlite_course_routes import sqlite_course_bp
from routes.sqlite_certificate_routes import sqlite_certificate_bp
from routes.admin_routes import admin_bp


app = Flask(__name__)

CORS(app)

app.register_blueprint(sqlite_auth_bp, url_prefix="/auth")
app.register_blueprint(sqlite_course_bp, url_prefix="/courses")
app.register_blueprint(sqlite_certificate_bp, url_prefix="/certificates")
app.register_blueprint(admin_bp, url_prefix="/admin")

@app.route("/")
def home():
    return "FreeLearn LMS Backend is running with SQLite!"

if __name__ == "__main__":
    print("Initializing SQLite database...")
    create_tables()
    print("Starting Flask server...")
    app.run(debug=True)