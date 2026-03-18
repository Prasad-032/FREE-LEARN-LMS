from flask import Flask
from flask_cors import CORS
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mysql_models import create_tables
from routes.mysql_auth_routes import mysql_auth_bp
from routes.mysql_course_routes import mysql_course_bp
from routes.mysql_certificate_routes import mysql_certificate_bp
from routes.admin_routes import admin_bp


app = Flask(__name__)

CORS(app)

app.register_blueprint(mysql_auth_bp, url_prefix="/auth")
app.register_blueprint(mysql_course_bp, url_prefix="/courses")
app.register_blueprint(mysql_certificate_bp, url_prefix="/certificates")
app.register_blueprint(admin_bp, url_prefix="/admin")

@app.route("/")
def home():
    return "FreeLearn LMS Backend is running with MySQL on Network!"

if __name__ == "__main__":
    print("Initializing MySQL database...")
    try:
        create_tables()
        print("✅ MySQL connection successful!")
    except Exception as e:
        print(f"❌ MySQL connection failed: {e}")
        print("Please check your mysql_models.py configuration")
        exit(1)
    
    print("Starting Flask server...")
    print("Server will be accessible from other devices on the network")
    # host='0.0.0.0' allows access from other devices on the network
    app.run(host='0.0.0.0', port=5000, debug=True)
