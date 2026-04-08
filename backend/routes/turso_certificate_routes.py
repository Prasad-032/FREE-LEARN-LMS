"""
Certificate Routes — Turso DB (production)

PDFs are stored as base64 directly in the database.
This avoids Render's ephemeral filesystem problem where
uploaded files are lost on every redeploy.
"""
from flask import Blueprint, request, jsonify, Response
import sys, os, base64, datetime
from werkzeug.utils import secure_filename

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from jwt_utils import jwt_required

turso_certificate_bp = Blueprint("turso_certificates", __name__)

ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE_MB = 10  # reject files larger than 10 MB


def allowed_file(fn):
    return '.' in fn and fn.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def row_to_dict(columns, row):
    return dict(zip(columns, row))


# ── Ensure file_data column exists (run once, safe to repeat) ─────────────────
def _ensure_file_data_column():
    try:
        execute("ALTER TABLE certificates ADD COLUMN file_data TEXT")
    except Exception:
        pass  # column already exists — that's fine

_ensure_file_data_column()


# ── Upload ────────────────────────────────────────────────────────────────────
@turso_certificate_bp.route("/add", methods=["POST"])
@jwt_required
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

    # Read file bytes and check size
    file_bytes = file.read()
    if len(file_bytes) > MAX_FILE_SIZE_MB * 1024 * 1024:
        return jsonify({"message": f"File too large. Max {MAX_FILE_SIZE_MB} MB allowed"}), 400

    # Encode to base64 for DB storage
    file_b64 = base64.b64encode(file_bytes).decode('utf-8')

    ts       = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    filename = secure_filename(f"{user_id}_{name}_{ts}.pdf")

    result = execute(
        """INSERT INTO certificates
               (user_id, name, domain, file_path, file_data, uploaded_at)
           VALUES (?, ?, ?, ?, ?, ?)""",
        [str(user_id), name, domain, filename, file_b64,
         datetime.datetime.now().isoformat()]
    )

    return jsonify({
        "message": "Certificate added successfully",
        "certificate_id": result.last_insert_rowid
    }), 201


# ── List ──────────────────────────────────────────────────────────────────────
@turso_certificate_bp.route("/list/<user_id>", methods=["GET"])
@jwt_required
def list_certificates(user_id):
    # Never return file_data in the list — it's large and not needed here
    result = execute(
        """SELECT id, user_id, name, domain, file_path, uploaded_at
           FROM certificates
           WHERE user_id = ?
           ORDER BY uploaded_at DESC""",
        [str(user_id)]
    )
    certs = [row_to_dict(result.columns, row) for row in result.rows]
    return jsonify(certs), 200


# ── View / Download ───────────────────────────────────────────────────────────
@turso_certificate_bp.route("/download/<int:certificate_id>", methods=["GET"])
@jwt_required
def download_certificate(certificate_id):
    result = execute(
        "SELECT name, file_data FROM certificates WHERE id = ?",
        [certificate_id]
    )
    if not result.rows:
        return jsonify({"message": "Certificate not found"}), 404

    cert = row_to_dict(result.columns, result.rows[0])

    if not cert.get("file_data"):
        return jsonify({"message": "Certificate file not available"}), 404

    # Decode base64 back to bytes
    try:
        pdf_bytes = base64.b64decode(cert["file_data"])
    except Exception:
        return jsonify({"message": "Certificate data is corrupted"}), 500

    as_attachment = request.args.get('download', 'false').lower() == 'true'
    disposition   = 'attachment' if as_attachment else 'inline'

    return Response(
        pdf_bytes,
        mimetype='application/pdf',
        headers={
            'Content-Disposition': f'{disposition}; filename="{cert["name"]}.pdf"',
            'Content-Length': str(len(pdf_bytes))
        }
    )


# ── Delete ────────────────────────────────────────────────────────────────────
@turso_certificate_bp.route("/delete/<int:certificate_id>", methods=["DELETE"])
@jwt_required
def delete_certificate(certificate_id):
    result = execute(
        "SELECT id FROM certificates WHERE id = ?",
        [certificate_id]
    )
    if not result.rows:
        return jsonify({"message": "Certificate not found"}), 404

    execute("DELETE FROM certificates WHERE id = ?", [certificate_id])
    return jsonify({"message": "Certificate deleted successfully"}), 200


# ── Public endpoint (no auth) ─────────────────────────────────────────────────
@turso_certificate_bp.route("/public/<user_id>", methods=["GET"])
def public_certificates(user_id):
    """Returns certificate names and domains only — no auth, no file data."""
    result = execute(
        "SELECT name, domain FROM certificates WHERE user_id = ? ORDER BY uploaded_at DESC",
        [str(user_id)]
    )
    certs = [{"name": r[0], "domain": r[1]} for r in result.rows]
    return jsonify(certs), 200
