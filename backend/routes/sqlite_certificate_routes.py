from flask import Blueprint, request, jsonify, send_file
import sys
import os
from datetime import datetime
from werkzeug.utils import secure_filename

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection
from jwt_utils import jwt_required

sqlite_certificate_bp = Blueprint("sqlite_certificates", __name__)

# Configure upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'uploads', 'certificates')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@sqlite_certificate_bp.route("/add", methods=["POST"])
@jwt_required
def add_certificate():
    user_id = request.form.get("user_id")
    name = request.form.get("name")
    domain = request.form.get("domain")
    
    print(f"[CERTIFICATE ADD] Received: user_id={user_id}, name={name}, domain={domain}")
    
    if 'file' not in request.files:
        print("[CERTIFICATE ADD] Error: No file in request")
        return jsonify({"message": "No file provided"}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        print("[CERTIFICATE ADD] Error: Empty filename")
        return jsonify({"message": "No file selected"}), 400
    
    if not allowed_file(file.filename):
        print(f"[CERTIFICATE ADD] Error: Invalid file type: {file.filename}")
        return jsonify({"message": "Only PDF files are allowed"}), 400
    
    if not all([user_id, name, domain]):
        print("[CERTIFICATE ADD] Error: Missing required fields")
        return jsonify({"message": "All fields are required"}), 400
    
    # Save file
    filename = secure_filename(f"{user_id}_{name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf")
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)
    print(f"[CERTIFICATE ADD] File saved to: {file_path}")
    
    # Save to database
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO certificates (user_id, name, domain, file_path, uploaded_at)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, name, domain, file_path, datetime.now().isoformat()))
    
    conn.commit()
    certificate_id = cursor.lastrowid
    conn.close()
    
    print(f"[CERTIFICATE ADD] Success: certificate_id={certificate_id}")
    
    return jsonify({
        "message": "Certificate added successfully",
        "certificate_id": certificate_id
    }), 201


@sqlite_certificate_bp.route("/list/<user_id>", methods=["GET"])
@jwt_required
def list_certificates(user_id):
    print(f"[CERTIFICATE LIST] Fetching certificates for user_id={user_id}")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT * FROM certificates WHERE user_id = ? ORDER BY uploaded_at DESC", 
        (user_id,)
    )
    certificates = cursor.fetchall()
    conn.close()
    
    print(f"[CERTIFICATE LIST] Found {len(certificates)} certificates")
    
    return jsonify([dict(cert) for cert in certificates]), 200


@sqlite_certificate_bp.route("/download/<int:certificate_id>", methods=["GET"])
@jwt_required
def download_certificate(certificate_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT file_path, name FROM certificates WHERE id = ?",
        (certificate_id,)
    )
    certificate = cursor.fetchone()
    conn.close()
    
    if not certificate:
        return jsonify({"message": "Certificate not found"}), 404
    
    file_path = certificate["file_path"]
    
    if not os.path.exists(file_path):
        return jsonify({"message": "Certificate file not found"}), 404
    
    # Check if this is for viewing (inline) or downloading
    # If no 'download' parameter, show inline for viewing
    as_attachment = request.args.get('download', 'false').lower() == 'true'
    
    return send_file(file_path, as_attachment=as_attachment, download_name=f"{certificate['name']}.pdf", mimetype='application/pdf')


@sqlite_certificate_bp.route("/delete/<int:certificate_id>", methods=["DELETE"])
@jwt_required
def delete_certificate(certificate_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get file path before deleting
    cursor.execute(
        "SELECT file_path FROM certificates WHERE id = ?",
        (certificate_id,)
    )
    certificate = cursor.fetchone()
    
    if not certificate:
        conn.close()
        return jsonify({"message": "Certificate not found"}), 404
    
    # Delete from database
    cursor.execute("DELETE FROM certificates WHERE id = ?", (certificate_id,))
    conn.commit()
    conn.close()
    
    # Delete file
    file_path = certificate["file_path"]
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
        except Exception as e:
            print(f"Error deleting file: {e}")
    
    return jsonify({"message": "Certificate deleted successfully"}), 200


# ── Public endpoint (no auth) ─────────────────────────────────────────────────
@sqlite_certificate_bp.route("/public/<user_id>", methods=["GET"])
def public_certificates(user_id):
    """Returns certificate names and domains only — no auth, no file data."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT name, domain FROM certificates WHERE user_id = ? ORDER BY uploaded_at DESC",
        (str(user_id),)
    )
    certs = [{"name": r["name"], "domain": r["domain"]} for r in cursor.fetchall()]
    conn.close()
    return jsonify(certs), 200
