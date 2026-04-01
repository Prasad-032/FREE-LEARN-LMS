from flask import Blueprint, request, jsonify
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from datetime import datetime

turso_course_bp = Blueprint("turso_courses", __name__)

def row_to_dict(columns, row):
    return dict(zip(columns, row))


@turso_course_bp.route("/add", methods=["POST"])
def add_course():
    data = request.get_json()
    user_id       = data.get("user_id")
    title         = data.get("title")
    platform      = data.get("platform")
    link          = data.get("link")
    total_lessons = data.get("total_lessons")

    if not all([user_id, title, platform, link, total_lessons]):
        return jsonify({"message": "All fields are required"}), 400

    result = execute(
        "INSERT INTO courses (user_id, title, platform, link, total_lessons, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        [str(user_id), title, platform, link, total_lessons, "Not Started", datetime.now().isoformat()]
    )
    return jsonify({"message": "Course added successfully", "course_id": result.last_insert_rowid}), 201


@turso_course_bp.route("/list/<user_id>", methods=["GET"])
def list_courses(user_id):
    result = execute("SELECT * FROM courses WHERE user_id = ?", [str(user_id)])
    courses = [row_to_dict(result.columns, row) for row in result.rows]
    return jsonify(courses), 200


@turso_course_bp.route("/update-progress", methods=["POST"])
def update_progress():
    data              = request.get_json()
    course_id         = data.get("course_id")
    completed_lessons = data.get("completed_lessons")
    total_lessons     = data.get("total_lessons")

    if course_id is None or completed_lessons is None:
        return jsonify({"message": "course_id and completed_lessons are required"}), 400

    result = execute("SELECT total_lessons FROM courses WHERE id = ?", [course_id])
    if not result.rows:
        return jsonify({"message": "Course not found"}), 404

    current_total = total_lessons if total_lessons is not None else result.rows[0][0]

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

    # Update streak
    try:
        uid_res = execute("SELECT user_id FROM courses WHERE id = ?", [course_id])
        if uid_res.rows:
            from routes.turso_streak_routes import _update_streak_turso
            _update_streak_turso(uid_res.rows[0][0])
    except Exception:
        pass

    # Auto-log activity
    try:
        duration_seconds = int(data.get("duration_seconds", 0))
        action = "course_completed" if status == "Completed" else "progress_update"
        cinfo = execute("SELECT title FROM courses WHERE id = ?", [course_id])
        if cinfo.rows:
            title = cinfo.rows[0][0]
            def _fmt(secs):
                if secs <= 0: return None
                m = secs // 60
                if m < 60: return f"{m} minute{'s' if m!=1 else ''}"
                h = m // 60; rm = m % 60
                return f"{h} hr {rm} min" if rm else f"{h} hr{'s' if h!=1 else ''}"
            dur = _fmt(duration_seconds)
            uid_r = execute("SELECT user_id FROM courses WHERE id = ?", [course_id])
            uid = str(uid_r.rows[0][0]) if uid_r.rows else None
            if uid:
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
    except Exception:
        pass

    return jsonify({"message": "Progress updated successfully"}), 200


@turso_course_bp.route("/delete/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    result = execute("SELECT id FROM courses WHERE id = ?", [course_id])
    if not result.rows:
        return jsonify({"message": "Course not found"}), 404

    execute("DELETE FROM courses WHERE id = ?", [course_id])
    return jsonify({"message": "Course deleted successfully"}), 200
