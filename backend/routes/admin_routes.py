"""
Admin Routes - Super Admin Management APIs
All routes require admin role verification
"""
from flask import Blueprint, request, jsonify
import sys, os, traceback
from functools import wraps
from werkzeug.security import check_password_hash

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute

admin_bp = Blueprint("admin", __name__)


def row_to_dict(columns, row):
    return dict(zip(columns, row))


def rows_to_list(result):
    return [row_to_dict(result.columns, row) for row in result.rows]


# ── Auth decorator ────────────────────────────────────────────────────────────
def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        user_id = request.headers.get('X-User-ID') or request.args.get('admin_id')
        if not user_id:
            return jsonify({"error": "Unauthorized - No user ID provided"}), 401

        result = execute("SELECT role FROM users WHERE id = ? OR email = ?", [user_id, user_id])
        if not result.rows:
            return jsonify({"error": "Forbidden - Admin access required"}), 403

        role = result.rows[0][0]
        if role not in ('admin', 'super_admin'):
            return jsonify({"error": "Forbidden - Admin access required"}), 403

        return f(*args, **kwargs)
    return decorated


# ── Admin Login ───────────────────────────────────────────────────────────────
@admin_bp.route("/login", methods=["POST"])
def admin_login():
    data     = request.json
    email    = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    # Fetch stored password hash (or plain text for legacy admins)
    result = execute(
        "SELECT id, name, email, role, password FROM users WHERE email = ? AND role IN ('admin', 'super_admin')",
        [email]
    )

    if not result.rows:
        return jsonify({"error": "Invalid admin credentials"}), 401

    admin = row_to_dict(result.columns, result.rows[0])
    stored_pw = admin.get("password", "")

    # Support both hashed (new) and plain text (legacy) passwords
    pw_ok = False
    if stored_pw.startswith("pbkdf2:") or stored_pw.startswith("scrypt:"):
        pw_ok = check_password_hash(stored_pw, password)
    else:
        pw_ok = (stored_pw == password)  # legacy plain text

    if not pw_ok:
        return jsonify({"error": "Invalid admin credentials"}), 401

    return jsonify({
        "success":  True,
        "admin_id": admin["id"],
        "name":     admin["name"],
        "email":    admin["email"],
        "role":     admin["role"]
    }), 200


# ── Stats ─────────────────────────────────────────────────────────────────────
@admin_bp.route("/stats", methods=["GET"])
@admin_required
def get_stats():
    try:
        total_users        = execute("SELECT COUNT(*) FROM users WHERE role = 'user'").rows[0][0]
        active_users_res   = execute("SELECT COUNT(DISTINCT user_id) FROM courses").rows[0][0]
        total_courses      = execute("SELECT COUNT(*) FROM courses").rows[0][0]
        total_chapters_res = execute("SELECT SUM(total_lessons) FROM courses").rows[0][0]
        total_certificates = execute("SELECT COUNT(*) FROM certificates").rows[0][0]

        return jsonify({
            "total_users":        total_users,
            "active_users":       active_users_res or 0,
            "disabled_users":     0,
            "total_courses":      total_courses,
            "total_chapters":     total_chapters_res or 0,
            "total_certificates": total_certificates
        }), 200

    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# ── All Users ─────────────────────────────────────────────────────────────────
@admin_bp.route("/users", methods=["GET"])
@admin_required
def get_all_users():
    try:
        result = execute(
            "SELECT id, name, email, created_at, role FROM users WHERE role = 'user' ORDER BY created_at DESC"
        )
        users = []
        for row in result.rows:
            user = row_to_dict(result.columns, row)
            uid  = str(user['id'])

            courses_count = execute(
                "SELECT COUNT(*) FROM courses WHERE user_id = ?", [uid]
            ).rows[0][0]

            certs_count = execute(
                "SELECT COUNT(*) FROM certificates WHERE user_id = ?", [uid]
            ).rows[0][0]

            users.append({
                **user,
                "courses_count":      courses_count,
                "certificates_count": certs_count,
                "status":             "active"
            })

        return jsonify({"users": users}), 200

    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# ── User Details ──────────────────────────────────────────────────────────────
@admin_bp.route("/users/<user_id>", methods=["GET"])
@admin_required
def get_user_details(user_id):
    try:
        result = execute(
            "SELECT id, name, email, created_at, role FROM users WHERE id = ?", [user_id]
        )
        if not result.rows:
            return jsonify({"error": f"User not found with id: {user_id}"}), 404

        user     = row_to_dict(result.columns, result.rows[0])
        uid      = str(user['id'])

        # Courses
        c_result = execute(
            "SELECT id, title, platform, status, completed_lessons, total_lessons, link, created_at FROM courses WHERE user_id = ? ORDER BY created_at DESC",
            [uid]
        )
        courses = rows_to_list(c_result)

        total_courses      = len(courses)
        completed_courses  = sum(1 for c in courses if c['status'] == 'Completed')
        in_progress        = sum(1 for c in courses if c['status'] == 'In Progress')
        total_lessons      = sum(c['total_lessons'] or 0 for c in courses)
        completed_lessons  = sum(c['completed_lessons'] or 0 for c in courses)

        # Certificates
        cert_result  = execute(
            "SELECT id, name, domain, file_path, uploaded_at FROM certificates WHERE user_id = ? ORDER BY uploaded_at DESC",
            [uid]
        )
        certificates = rows_to_list(cert_result)

        # Streak (graceful)
        try:
            s_result       = execute("SELECT current_streak FROM streaks WHERE user_id = ?", [user_id])
            current_streak = s_result.rows[0][0] if s_result.rows else 0
        except Exception:
            current_streak = 0

        completion_rate = round(completed_lessons / total_lessons * 100, 1) if total_lessons > 0 else 0.0

        return jsonify({
            "user":         user,
            "courses":      courses,
            "certificates": certificates,
            "statistics": {
                "total_courses":      total_courses,
                "completed_courses":  completed_courses,
                "in_progress_courses": in_progress,
                "total_lessons":      total_lessons,
                "completed_lessons":  completed_lessons,
                "total_certificates": len(certificates),
                "total_study_time":   0,
                "study_days":         0,
                "current_streak":     current_streak,
                "notes_count":        0,
                "completion_rate":    completion_rate
            }
        }), 200

    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# ── Disable / Enable (stub) ───────────────────────────────────────────────────
@admin_bp.route("/users/<user_id>/disable", methods=["POST"])
@admin_required
def disable_user(user_id):
    return jsonify({"message": "Disable feature coming soon", "user_id": user_id}), 200

@admin_bp.route("/users/<user_id>/enable", methods=["POST"])
@admin_required
def enable_user(user_id):
    return jsonify({"message": "Enable feature coming soon", "user_id": user_id}), 200


# ── All Courses (admin view) ──────────────────────────────────────────────────
@admin_bp.route("/courses", methods=["GET"])
@admin_required
def get_all_courses():
    try:
        result = execute("""
            SELECT c.id, c.title, c.platform, c.link, c.status,
                   c.total_lessons, c.completed_lessons, c.created_at,
                   u.name as user_name, u.email as user_email
            FROM courses c
            JOIN users u ON CAST(c.user_id AS INTEGER) = u.id
            ORDER BY c.created_at DESC
            LIMIT 100
        """)
        return jsonify({"courses": rows_to_list(result)}), 200
    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500
