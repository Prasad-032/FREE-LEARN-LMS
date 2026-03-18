from flask import Blueprint, request, jsonify, send_file
import sys
import os
from datetime import datetime
from werkzeug.utils import secure_filename

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mysql_models import get_db_connection, dict_cursor

mysql_certificate_bp = Blueprint("mysql_certificates", __name__)

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads', 'certificates')
ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@mysql_certificate_bp.route("/upload", methods=["POST"])
def upload_certificate():
    if 'certificate' not in request.files:
        return jsonify({"message": "No file provided"}), 400
    
    file = request.files['certificate']
    user_id = request.form.get('user_id')
    name = request.form.get('name')
    domain = request.form.get('domain')
    
    if not all([user_id, name, domain]):
        return jsonify({"message": "user_id, name, and domain are required"}), 400
    
    if file.filename == '':
        return jsonify({"message": "No file selected"}), 400
    
    if file and allowed_file(file.filename):
        # Create unique filename
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        filename = secure_filename(f"{user_id}_{name}_{timestamp}.{file.filename.rsplit('.', 1)[1].lower()}")
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        # Save file
        file.save(filepath)
        
        # Save to database
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            """
            INSERT INTO certificates (user_id, name, domain, file_path, uploaded_at)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (user_id, name, domain, filepath, datetime.now())
        )
        
        conn.commit()
        certificate_id = cursor.lastrowid
        cursor.close()
        conn.close()
        
        return jsonify({
            "message": "Certificate uploaded successfully",
            "certificate_id": certificate_id,
            "file_path": filepath
        }), 201
    
    return jsonify({"message": "Invalid file type"}), 400


@mysql_certificate_bp.route("/list/<user_id>", methods=["GET"])
def list_certificates(user_id):
    conn = get_db_connection()
    cursor = dict_cursor(conn)
    
    cursor.execute(
        "SELECT * FROM certificates WHERE user_id = %s ORDER BY uploaded_at DESC",
        (user_id,)
    )
    certificates = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(certificates), 200


@mysql_certificate_bp.route("/download/<int:certificate_id>", methods=["GET"])
def download_certificate(certificate_id):
    conn = get_db_connection()
    cursor = dict_cursor(conn)

    cursor.execute("SELECT file_path, name FROM certificates WHERE id = %s", (certificate_id,))
    certificate = cursor.fetchone()
    cursor.close()
    conn.close()

    if not certificate:
        return jsonify({"message": "Certificate not found"}), 404

    file_path = certificate["file_path"]
    if not os.path.exists(file_path):
        return jsonify({"message": "Certificate file not found"}), 404

    as_attachment = request.args.get('download', 'false').lower() == 'true'
    return send_file(file_path, as_attachment=as_attachment,
                     download_name=f"{certificate['name']}.pdf", mimetype='application/pdf')


@mysql_certificate_bp.route("/delete/<int:certificate_id>", methods=["DELETE"])
def delete_certificate(certificate_id):
    conn = get_db_connection()
    cursor = dict_cursor(conn)
    
    # Get certificate info
    cursor.execute("SELECT * FROM certificates WHERE id = %s", (certificate_id,))
    certificate = cursor.fetchone()
    
    if not certificate:
        cursor.close()
        conn.close()
        return jsonify({"message": "Certificate not found"}), 404
    
    # Delete file from filesystem
    try:
        if os.path.exists(certificate['file_path']):
            os.remove(certificate['file_path'])
    except Exception as e:
        print(f"Error deleting file: {e}")
    
    # Delete from database
    cursor.execute("DELETE FROM certificates WHERE id = %s", (certificate_id,))
    conn.commit()
    
    cursor.close()
    conn.close()
    
    return jsonify({"message": "Certificate deleted successfully"}), 200
