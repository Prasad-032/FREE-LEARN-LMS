"""
Admin Routes — requires Firebase token with role='admin' custom claim.
"""
from flask import Blueprint, request, jsonify, g
import sys, os, traceback
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from jwt_utils import admin_firebase_required

admin_bp = Blueprint("admin", __name__)


def rows_to_list(result):
    return [dict(zip(result.columns, row)) for row in result.rows]


# ── Stats ─────────────────────────────────────────────────────────────────────
@admin_bp.route("/stats", methods=["GET"])
@admin_firebase_required
def get_stats():
    try:
        total_users   = execute("SELECT COUNT(DISTINCT uid) FROM user_profiles").rows[0][0]
        active_users  = execute("SELECT COUNT(DISTINCT user_id) FROM courses").rows[0][0]
        total_courses = execute("SELECT COUNT(*) FROM courses").rows[0][0]
        total_lessons = execute("SELECT COALESCE(SUM(total_lessons),0) FROM courses").rows[0][0]
        total_certs   = execute("SELECT COUNT(*) FROM certificates").rows[0][0]

        return jsonify({
            "total_users":        total_users or 0,
            "active_users":       active_users or 0,
            "disabled_users":     0,
            "total_courses":      total_courses or 0,
            "total_chapters":     total_lessons or 0,
            "total_certificates": total_certs or 0,
        }), 200
    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# ── All Users ─────────────────────────────────────────────────────────────────
@admin_bp.route("/users", methods=["GET"])
@admin_firebase_required
def get_all_users():
    try:
        result = execute(
            "SELECT uid, name, email, created_at FROM user_profiles ORDER BY created_at DESC"
        )
        users = []
        for row in result.rows:
            user = dict(zip(result.columns, row))
            uid  = user["uid"]

            courses_count = execute(
                "SELECT COUNT(*) FROM courses WHERE user_id = ?", [uid]
            ).rows[0][0]
            certs_count = execute(
                "SELECT COUNT(*) FROM certificates WHERE user_id = ?", [uid]
            ).rows[0][0]

            users.append({
                **user,
                "id":                   uid,
                "courses_count":        courses_count,
                "certificates_count":   certs_count,
                "status":               "active",
            })

        return jsonify({"users": users}), 200
    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# ── User Details ──────────────────────────────────────────────────────────────
@admin_bp.route("/users/<user_id>", methods=["GET"])
@admin_firebase_required
def get_user_details(user_id):
    try:
        profile = execute(
            "SELECT uid, name, email, created_at FROM user_profiles WHERE uid = ?", [user_id]
        )
        if not profile.rows:
            return jsonify({"error": "User not found"}), 404

        user = dict(zip(profile.columns, profile.rows[0]))

        c_result = execute(
            "SELECT id, title, platform, status, completed_lessons, total_lessons, link, created_at FROM courses WHERE user_id = ? ORDER BY created_at DESC",
            [user_id]
        )
        courses = rows_to_list(c_result)

        cert_result = execute(
            "SELECT id, name, domain, file_path, uploaded_at FROM certificates WHERE user_id = ? ORDER BY uploaded_at DESC",
            [user_id]
        )
        certificates = rows_to_list(cert_result)

        try:
            s = execute("SELECT current_streak FROM streaks WHERE user_id = ?", [user_id])
            streak = s.rows[0][0] if s.rows else 0
        except Exception:
            streak = 0

        total_lessons     = sum(c.get("total_lessons") or 0 for c in courses)
        completed_lessons = sum(c.get("completed_lessons") or 0 for c in courses)
        completed_courses = sum(1 for c in courses if c.get("status") == "Completed")

        return jsonify({
            "user":         user,
            "courses":      courses,
            "certificates": certificates,
            "statistics": {
                "total_courses":       len(courses),
                "completed_courses":   completed_courses,
                "in_progress_courses": sum(1 for c in courses if c.get("status") == "In Progress"),
                "total_lessons":       total_lessons,
                "completed_lessons":   completed_lessons,
                "total_certificates":  len(certificates),
                "current_streak":      streak,
                "completion_rate":     round(completed_lessons / total_lessons * 100, 1) if total_lessons else 0,
            }
        }), 200
    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


@admin_bp.route("/users/<user_id>/disable", methods=["POST"])
@admin_firebase_required
def disable_user(user_id):
    return jsonify({"message": "Feature coming soon"}), 200

@admin_bp.route("/users/<user_id>/enable", methods=["POST"])
@admin_firebase_required
def enable_user(user_id):
    return jsonify({"message": "Feature coming soon"}), 200
