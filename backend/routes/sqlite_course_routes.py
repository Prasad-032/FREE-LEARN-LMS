from flask import Blueprint, request, jsonify
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection

sqlite_course_bp = Blueprint("sqlite_courses", __name__)

@sqlite_course_bp.route("/add", methods=["POST"])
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

    return jsonify({"message":"Progress updated successfully"}), 200


@sqlite_course_bp.route("/delete/<int:course_id>", methods=["DELETE"])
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
