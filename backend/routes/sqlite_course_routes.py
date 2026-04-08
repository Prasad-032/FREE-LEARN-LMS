from flask import Blueprint, request, jsonify
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection
from routes.sqlite_streak_routes import _update_streak
from jwt_utils import jwt_required

sqlite_course_bp = Blueprint("sqlite_courses", __name__)

@sqlite_course_bp.route("/add", methods=["POST"])
@jwt_required
def add_course():
    data = request.get_json()

    user_id = data.get("user_id")
    title = data.get("title")
    platform = data.get("platform")
    link = data.get("link")
    total_lessons = data.get("total_lessons")

    if not all([user_id, title, platform, link, total_lessons]):
        return jsonify({"message":"All fields are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO courses (user_id, title, platform, link, total_lessons, status, created_at)
    VALUES (?,?,?,?,?,?,?)
    """, (
        user_id,
        title, 
        platform,
        link,
        total_lessons,
        "Not Started",
        datetime.now()
    ))

    conn.commit()
    course_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Course added successfully",
        "course_id": course_id
    }), 201


@sqlite_course_bp.route("/list/<user_id>", methods=["GET"])
@jwt_required
def list_courses(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM courses WHERE user_id = ?", (user_id,)
    )
    courses = cursor.fetchall()
    conn.close()

    return jsonify([dict(course) for course in courses]), 200


@sqlite_course_bp.route("/update-progress", methods=["POST"])
@jwt_required
def update_progress():
    data = request.get_json()

    course_id = data.get("course_id")
    completed_lessons = data.get("completed_lessons")
    total_lessons = data.get("total_lessons")  # Optional parameter for adding chapters

    if course_id is None or completed_lessons is None:
        return jsonify({"message": "course_id and completed_lessons are required"}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT total_lessons FROM courses WHERE id = ?",
        (course_id,)
    )
    course = cursor.fetchone()

    if not course:
        conn.close()
        return jsonify({"message": "Course not found"}), 404

    # Use provided total_lessons if available, otherwise use existing value
    if total_lessons is not None:
        current_total_lessons = total_lessons
    else:
        current_total_lessons = course["total_lessons"]

    if completed_lessons > current_total_lessons:
        conn.close()
        return jsonify({"message": "Completed lessons cannot exceed total lessons"}), 400

    status = "Completed" if completed_lessons == current_total_lessons else "In Progress"

    # Update both completed_lessons and total_lessons (if provided)
    if total_lessons is not None:
        cursor.execute(
            """
            UPDATE courses
            SET completed_lessons = ?, total_lessons = ?, status = ?
            WHERE id = ?
            """,
            (completed_lessons, total_lessons, status, course_id)
        )
    else:
        cursor.execute(
            """
            UPDATE courses
            SET completed_lessons = ?, status = ?
            WHERE id = ?
            """,
            (completed_lessons, status, course_id)
        )

    conn.commit()
    conn.close()

    # Update streak
    try:
        conn_s = get_db_connection()
        c2 = conn_s.cursor()
        c2.execute("SELECT user_id FROM courses WHERE id = ?", (course_id,))
        row = c2.fetchone()
        if row:
            _update_streak(row["user_id"], conn_s)
        conn_s.close()
    except Exception:
        pass

    # Auto-log the activity (never blocks the main response)
    try:
        duration_seconds = int(data.get("duration_seconds", 0))
        action = "course_completed" if status == "Completed" else "progress_update"
        conn2 = get_db_connection()
        c2 = conn2.cursor()
        c2.execute("SELECT title, user_id FROM courses WHERE id = ?", (course_id,))
        cinfo = c2.fetchone()
        conn2.close()
        if cinfo:
            def _fmt(secs):
                if secs <= 0: return None
                m = secs // 60
                if m < 60: return f"{m} minute{'s' if m!=1 else ''}"
                h = m // 60; rm = m % 60
                return f"{h} hr {rm} min" if rm else f"{h} hr{'s' if h!=1 else ''}"
            dur_label = _fmt(duration_seconds)
            new_lessons = data.get("lessons_completed", 0)
            if action == "course_completed":
                desc = f"Completed {cinfo['title']}"
                if dur_label: desc += f" in {dur_label}"
            else:
                if new_lessons and new_lessons > 0:
                    desc = f"Completed {new_lessons} lesson{'s' if new_lessons!=1 else ''} in {cinfo['title']}"
                else:
                    desc = f"Updated progress in {cinfo['title']}"
                if dur_label: desc += f" ({dur_label})"
            conn3 = get_db_connection()
            c3 = conn3.cursor()
            c3.execute("""
                INSERT INTO activity_log
                    (user_id, course_id, course_title, action_type, duration_seconds, description, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (str(cinfo["user_id"]), course_id, cinfo["title"],
                  action, duration_seconds, desc, datetime.now().isoformat()))
            conn3.commit()
            conn3.close()
    except Exception:
        pass

    return jsonify({"message":"Progress updated successfully"}), 200


@sqlite_course_bp.route("/delete/<int:course_id>", methods=["DELETE"])
@jwt_required
def delete_course(course_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if course exists
    cursor.execute("SELECT * FROM courses WHERE id = ?", (course_id,))
    course = cursor.fetchone()

    if not course:
        conn.close()
        return jsonify({"message": "Course not found"}), 404

    # Delete the course
    cursor.execute("DELETE FROM courses WHERE id = ?", (course_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Course deleted successfully"}), 200


# ── Public endpoint (no auth) ─────────────────────────────────────────────────
@sqlite_course_bp.route("/public/<user_id>", methods=["GET"])
def public_courses(user_id):
    """Returns completed courses for a user — no auth required."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT title, platform FROM courses WHERE user_id = ? AND status = 'Completed'",
        (str(user_id),)
    )
    courses = [{"title": r["title"], "platform": r["platform"]} for r in cursor.fetchall()]
    conn.close()
    return jsonify(courses), 200
