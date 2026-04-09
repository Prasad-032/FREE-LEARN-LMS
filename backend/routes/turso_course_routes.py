from flask import Blueprint, request, jsonify, g
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from datetime import datetime
from jwt_utils import jwt_required

turso_course_bp = Blueprint("turso_courses", __name__)

def row_to_dict(columns, row):
    return dict(zip(columns, row))

def _sanitize(text, max_len=200):
    if not text or not isinstance(text, str): return None
    import re
    text = re.sub(r'<[^>]+>', '', text)
    return text.strip()[:max_len]

def _resolve_user_id(raw_id):
    """
    Accept either a numeric DB id or a Firebase UID string.
    Returns the string user_id to use in queries.
    Firebase UIDs are stored as the 'password' field during signup,
    but the actual user_id in courses table is whatever was passed at add time.
    We just pass through — courses are keyed by whatever user_id was stored.
    """
    return str(raw_id) if raw_id else None


@turso_course_bp.route("/add", methods=["POST"])
@jwt_required
def add_course():
    data = request.get_json()
    user_id       = data.get("user_id")
    title         = _sanitize(data.get("title"), 200)
    platform      = _sanitize(data.get("platform"), 100)
    link          = data.get("link", "").strip()[:500]
    total_lessons = data.get("total_lessons")

    if not all([user_id, title, platform, link]):
        return jsonify({"message": "All fields are required"}), 400
    try:
        total_lessons = int(total_lessons)
        if total_lessons < 1 or total_lessons > 1000:
            return jsonify({"message": "Total lessons must be between 1 and 1000"}), 400
    except (TypeError, ValueError):
        return jsonify({"message": "Total lessons must be a valid number"}), 400

    result = execute(
        "INSERT INTO courses (user_id, title, platform, link, total_lessons, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        [str(user_id), title, platform, link, total_lessons, "Not Started", datetime.now().isoformat()]
    )
    return jsonify({"message": "Course added successfully", "course_id": result.last_insert_rowid}), 201


@turso_course_bp.route("/list/<user_id>", methods=["GET"])
@jwt_required
def list_courses(user_id):
    result = execute("SELECT * FROM courses WHERE user_id = ?", [str(user_id)])
    courses = [row_to_dict(result.columns, row) for row in result.rows]
    return jsonify(courses), 200


@turso_course_bp.route("/update-progress", methods=["POST"])
@jwt_required
def update_progress():
    data              = request.get_json()
    course_id         = data.get("course_id")
    completed_lessons = data.get("completed_lessons")
    total_lessons     = data.get("total_lessons")

    if course_id is None or completed_lessons is None:
        return jsonify({"message": "course_id and completed_lessons are required"}), 400

    # Ownership check
    owner = execute("SELECT user_id, total_lessons FROM courses WHERE id = ?", [course_id])
    if not owner.rows:
        return jsonify({"message": "Course not found"}), 404
    if str(owner.rows[0][0]) != g.user_id:
        return jsonify({"message": "Forbidden"}), 403

    current_total = total_lessons if total_lessons is not None else owner.rows[0][1]

    if completed_lessons > current_total:
        return jsonify({"message": "Completed lessons cannot exceed total lessons"}), 400

    status = "Completed" if completed_lessons == current_total else "In Progress"

    if total_lessons is not None:
        execute(
            "UPDATE courses SET completed_lessons = ?, total_lessons = ?, status = ? WHERE id = ?",
            [completed_lessons, total_lessons, status, course_id]
        )
    else:
        execute(
            "UPDATE courses SET completed_lessons = ?, status = ? WHERE id = ?",
            [completed_lessons, status, course_id]
        )

    # Auto-log activity + update streak in one pass
    try:
        duration_seconds = int(data.get("duration_seconds", 0))
        action = "course_completed" if status == "Completed" else "progress_update"
        info = execute("SELECT title, user_id FROM courses WHERE id = ?", [course_id])
        if info.rows:
            title = info.rows[0][0]
            uid   = str(info.rows[0][1])
            def _fmt(secs):
                if secs <= 0: return None
                m = secs // 60
                if m < 60: return f"{m} minute{'s' if m!=1 else ''}"
                h = m // 60; rm = m % 60
                return f"{h} hr {rm} min" if rm else f"{h} hr{'s' if h!=1 else ''}"
            dur = _fmt(duration_seconds)
            if action == "course_completed":
                desc = f"Completed {title}" + (f" in {dur}" if dur else "")
            else:
                desc = f"Updated progress in {title}" + (f" ({dur})" if dur else "")
            execute("""
                INSERT INTO activity_log
                    (user_id, course_id, course_title, action_type, duration_seconds, description, timestamp)
                VALUES (?,?,?,?,?,?,?)
            """, [uid, course_id, title, action, duration_seconds, desc,
                  datetime.now().isoformat()])
            from routes.turso_streak_routes import _update_streak_turso
            _update_streak_turso(uid)
    except Exception:
        pass

    return jsonify({"message": "Progress updated successfully"}), 200


@turso_course_bp.route("/delete/<int:course_id>", methods=["DELETE"])
@jwt_required
def delete_course(course_id):
    # Ownership check
    result = execute("SELECT user_id FROM courses WHERE id = ?", [course_id])
    if not result.rows:
        return jsonify({"message": "Course not found"}), 404
    if str(result.rows[0][0]) != g.user_id:
        return jsonify({"message": "Forbidden"}), 403

    execute("DELETE FROM courses WHERE id = ?", [course_id])
    return jsonify({"message": "Course deleted successfully"}), 200


# ── Public endpoint (no auth) ─────────────────────────────────────────────────
@turso_course_bp.route("/public/<user_id>", methods=["GET"])
def public_courses(user_id):
    """Returns completed courses for a user — no auth required."""
    result = execute(
        "SELECT title, platform FROM courses WHERE user_id = ? AND status = 'Completed'",
        [str(user_id)]
    )
    courses = [{"title": r[0], "platform": r[1]} for r in result.rows]
    return jsonify(courses), 200
