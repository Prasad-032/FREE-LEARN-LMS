"""
Activity Log Routes
Records meaningful learning sessions with time spent.
Each entry = one real learning action + duration.
"""
from flask import Blueprint, request, jsonify
import sys, os
from datetime import datetime, date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection
from jwt_utils import jwt_required

sqlite_activity_bp = Blueprint("sqlite_activity", __name__)


def _fmt_duration(seconds):
    """Convert seconds to human-readable string: '25 minutes' or '1 hr 10 mins'."""
    if seconds < 60:
        return f"{seconds} sec"
    minutes = seconds // 60
    if minutes < 60:
        return f"{minutes} minute{'s' if minutes != 1 else ''}"
    hrs = minutes // 60
    mins = minutes % 60
    if mins == 0:
        return f"{hrs} hr{'s' if hrs != 1 else ''}"
    return f"{hrs} hr {mins} min"


# ── Log a session ─────────────────────────────────────────────────────────────
@sqlite_activity_bp.route("/log", methods=["POST"])
@jwt_required
def log_activity():
    """
    Called when:
    - A study session ends (user leaves course viewer)
    - Progress is updated manually
    - A course is marked complete

    Body: {
        user_id, course_id, course_title,
        action_type,       # "study_session" | "progress_update" | "course_completed"
        duration_seconds,  # time spent in seconds (0 if not tracked)
        lessons_completed  # optional — number of lessons done this session
    }
    """
    data = request.get_json()
    user_id          = data.get("user_id")
    course_id        = data.get("course_id")
    course_title     = data.get("course_title", "Unknown Course")
    action_type      = data.get("action_type", "study_session")
    duration_seconds = int(data.get("duration_seconds", 0))
    lessons_done     = data.get("lessons_completed", 0)

    if not user_id:
        return jsonify({"message": "user_id is required"}), 400

    # Build a human-readable description
    dur_str = _fmt_duration(duration_seconds) if duration_seconds > 0 else None

    if action_type == "course_completed":
        desc = f"Completed {course_title}"
        if dur_str:
            desc += f" in {dur_str}"
    elif action_type == "progress_update":
        if lessons_done and lessons_done > 0:
            desc = f"Completed {lessons_done} lesson{'s' if lessons_done != 1 else ''} in {course_title}"
        else:
            desc = f"Updated progress in {course_title}"
        if dur_str:
            desc += f" ({dur_str})"
    else:  # study_session
        if dur_str:
            desc = f"Studied {course_title} for {dur_str}"
        else:
            desc = f"Studied {course_title}"

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO activity_log
            (user_id, course_id, course_title, action_type, duration_seconds, description, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        str(user_id), course_id, course_title,
        action_type, duration_seconds, desc,
        datetime.now().isoformat()
    ))
    conn.commit()
    activity_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Activity logged",
        "activity_id": activity_id,
        "description": desc
    }), 201


# ── Get activity feed for a user ──────────────────────────────────────────────
@sqlite_activity_bp.route("/feed/<user_id>", methods=["GET"])
@jwt_required
def get_feed(user_id):
    """
    Returns last 30 activity entries grouped by date.
    Response: {
        today_minutes: int,
        today_entries: [...],
        grouped: { "2026-04-01": [...], ... }
    }
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, course_id, course_title, action_type,
               duration_seconds, description, timestamp
        FROM activity_log
        WHERE user_id = ?
        ORDER BY timestamp DESC
        LIMIT 50
    """, (str(user_id),))
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()

    today_str = date.today().isoformat()
    today_minutes = 0
    grouped = {}

    for row in rows:
        ts = row["timestamp"][:10]  # YYYY-MM-DD
        row["duration_label"] = _fmt_duration(row["duration_seconds"]) if row["duration_seconds"] > 0 else None
        row["is_today"] = (ts == today_str)

        if ts == today_str:
            today_minutes += row["duration_seconds"] // 60

        grouped.setdefault(ts, []).append(row)

    return jsonify({
        "today_minutes": today_minutes,
        "grouped": grouped
    }), 200


# ── Today's summary ───────────────────────────────────────────────────────────
@sqlite_activity_bp.route("/today/<user_id>", methods=["GET"])
@jwt_required
def today_summary(user_id):
    """Quick summary for the dashboard stat card."""
    today_str = date.today().isoformat()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT SUM(duration_seconds) as total_secs, COUNT(*) as entries
        FROM activity_log
        WHERE user_id = ? AND timestamp LIKE ?
    """, (str(user_id), f"{today_str}%"))
    row = cursor.fetchone()
    conn.close()

    total_secs = row["total_secs"] or 0
    return jsonify({
        "today_minutes": total_secs // 60,
        "today_label": _fmt_duration(total_secs),
        "entries": row["entries"] or 0
    }), 200
