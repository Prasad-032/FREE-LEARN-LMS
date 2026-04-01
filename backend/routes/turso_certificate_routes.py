from flask import Blueprint, request, jsonify, send_file
import sys, os, datetime
from werkzeug.utils import secure_filename
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute

turso_certificate_bp = Blueprint("turso_certificates", __name__)

UPLOAD_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'uploads', 'certificates'
)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXTENSIONS = {'pdf'}


def allowed_file(fn):
    return '.' in fn and fn.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def row_to_dict(columns, row):
    return dict(zip(columns, row))


@turso_certificate_bp.route("/add", methods=["POST"])
def add_certificate():
    user_id = request.form.get("user_id")
    name    = request.form.get("name")
    domain  = request.form.get("domain")

    if 'file' not in request.files:
        return jsonify({"message": "No file provided"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"message": "No file selected"}), 400
    if not allowed_file(file.filename):
        return jsonify({"message": "Only PDF files are allowed"}), 400
    if not all([user_id, name, domain]):
        return jsonify({"message": "All fields are required"}), 400

    ts        = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    filename  = secure_filename(f"{user_id}_{name}_{ts}.pdf")
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    result = execute(
        "INSERT INTO certificates (user_id, name, domain, file_path, uploaded_at) VALUES (?, ?, ?, ?, ?)",
        [str(user_id), name, domain, file_path, datetime.datetime.now().isoformat()]
    )
    return jsonify({
        "message": "Certificate added successfully",
        "certificate_id": result.last_insert_rowid
    }), 201


@turso_certificate_bp.route("/list/<user_id>", methods=["GET"])
def list_certificates(user_id):
    result = execute(
        "SELECT * FROM certificates WHERE user_id = ? ORDER BY uploaded_at DESC",
        [str(user_id)]
    )
    certs = [row_to_dict(result.columns, row) for row in result.rows]
    return jsonify(certs), 200


@turso_certificate_bp.route("/download/<int:certificate_id>", methods=["GET"])
def download_certificate(certificate_id):
    result = execute(
        "SELECT file_path, name FROM certificates WHERE id = ?",
        [certificate_id]
    )
    if not result.rows:
        return jsonify({"message": "Certificate not found"}), 404

    cert = row_to_dict(result.columns, result.rows[0])
    if not os.path.exists(cert["file_path"]):
        return jsonify({"message": "Certificate file not found on server"}), 404

    as_attachment = request.args.get('download', 'false').lower() == 'true'
    return send_file(
        cert["file_path"],
        as_attachment=as_attachment,
        download_name=f"{cert['name']}.pdf",
        mimetype='application/pdf'
    )


@turso_certificate_bp.route("/delete/<int:certificate_id>", methods=["DELETE"])
def delete_certificate(certificate_id):
    result = execute(
        "SELECT file_path FROM certificates WHERE id = ?",
        [certificate_id]
    )
    if not result.rows:
        return jsonify({"message": "Certificate not found"}), 404

    file_path = result.rows[0][0]
    execute("DELETE FROM certificates WHERE id = ?", [certificate_id])

    if os.path.exists(file_path):
        try:
            os.remove(file_path)
        except Exception as e:
            print(f"Error deleting file: {e}")

    return jsonify({"message": "Certificate deleted successfully"}), 200
