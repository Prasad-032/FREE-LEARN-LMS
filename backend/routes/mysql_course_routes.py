from flask import Blueprint, request, jsonify
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mysql_models import get_db_connection, dict_cursor

mysql_course_bp = Blueprint("mysql_courses", __name__)

@mysql_course_bp.route("/add", methods=["POST"])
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
    VALUES (%s, %s, %s, %s, %s, %s, %s)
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
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Course added successfully",
        "course_id": course_id
    }), 201


@mysql_course_bp.route("/list/<user_id>", methods=["GET"])
def list_courses(user_id):
    conn = get_db_connection()
    cursor = dict_cursor(conn)

    cursor.execute(
        "SELECT * FROM courses WHERE user_id = %s", (user_id,)
    )
    courses = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify(courses), 200


@mysql_course_bp.route("/update-progress", methods=["POST"])
def update_progress():
    data = request.get_json()

    course_id = data.get("course_id")
    completed_lessons = data.get("completed_lessons")
    total_lessons = data.get("total_lessons")

    if course_id is None or completed_lessons is None:
        return jsonify({"message": "course_id and completed_lessons are required"}), 400
    
    conn = get_db_connection()
    cursor = dict_cursor(conn)

    cursor.execute(
        "SELECT total_lessons FROM courses WHERE id = %s",
        (course_id,)
    )
    course = cursor.fetchone()

    if not course:
        cursor.close()
        conn.close()
        return jsonify({"message": "Course not found"}), 404

    if total_lessons is not None:
        current_total_lessons = total_lessons
    else:
        current_total_lessons = course["total_lessons"]

    if completed_lessons > current_total_lessons:
        cursor.close()
        conn.close()
        return jsonify({"message": "Completed lessons cannot exceed total lessons"}), 400

    status = "Completed" if completed_lessons == current_total_lessons else "In Progress"

    if total_lessons is not None:
        cursor.execute(
            """
            UPDATE courses
            SET completed_lessons = %s, total_lessons = %s, status = %s
            WHERE id = %s
            """,
            (completed_lessons, total_lessons, status, course_id)
        )
    else:
        cursor.execute(
            """
            UPDATE courses
            SET completed_lessons = %s, status = %s
            WHERE id = %s
            """,
            (completed_lessons, status, course_id)
        )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message":"Progress updated successfully"}), 200


@mysql_course_bp.route("/delete/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if course exists
    cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
    course = cursor.fetchone()

    if not course:
        cursor.close()
        conn.close()
        return jsonify({"message": "Course not found"}), 404

    # Delete the course
    cursor.execute("DELETE FROM courses WHERE id = %s", (course_id,))
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Course deleted successfully"}), 200
