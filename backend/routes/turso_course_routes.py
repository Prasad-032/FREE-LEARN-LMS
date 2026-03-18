from flask import Blueprint, request, jsonify
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from datetime import datetime

turso_course_bp = Blueprint("turso_courses", __name__)

def row_to_dict(columns, row):
    return dict(zip([c.name for c in columns], row))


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

    return jsonify({"message": "Progress updated successfully"}), 200


@turso_course_bp.route("/delete/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    result = execute("SELECT id FROM courses WHERE id = ?", [course_id])
    if not result.rows:
        return jsonify({"message": "Course not found"}), 404

    execute("DELETE FROM courses WHERE id = ?", [course_id])
    return jsonify({"message": "Course deleted successfully"}), 200
