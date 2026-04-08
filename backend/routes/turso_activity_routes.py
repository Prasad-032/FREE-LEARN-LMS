"""
Activity Log Routes — Turso DB variant (production)
"""
from flask import Blueprint, request, jsonify
import sys, os
from datetime import datetime, date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from jwt_utils import jwt_required

turso_activity_bp = Blueprint("turso_activity", __name__)


def _fmt(secs):
    if secs <= 0: return None
    m = secs // 60
    if m < 60: return f"{m} minute{'s' if m!=1 else ''}"
    h = m // 60; rm = m % 60
    return f"{h} hr {rm} min" if rm else f"{h} hr{'s' if h!=1 else ''}"


@turso_activity_bp.route("/log", methods=["POST"])
@jwt_required
def log_activity():
    data             = request.get_json()
    user_id          = data.get("user_id")
    course_id        = data.get("course_id")
    course_title     = data.get("course_title", "Unknown Course")
    action_type      = data.get("action_type", "study_session")
    duration_seconds = int(data.get("duration_seconds", 0))
    lessons_done     = data.get("lessons_completed", 0)

    if not user_id:
        return jsonify({"message": "user_id is required"}), 400

    dur_label = _fmt(duration_seconds)
    if action_type == "course_completed":
        desc = f"Completed {course_title}"
        if dur_label: desc += f" in {dur_label}"
    elif action_type == "progress_update":
        if lessons_done and lessons_done > 0:
            desc = f"Completed {lessons_done} lesson{'s' if lessons_done!=1 else ''} in {course_title}"
        else:
            desc = f"Updated progress in {course_title}"
        if dur_label: desc += f" ({dur_label})"
    else:
        desc = f"Studied {course_title} for {dur_label}" if dur_label else f"Studied {course_title}"

    result = execute("""
        INSERT INTO activity_log
            (user_id, course_id, course_title, action_type, duration_seconds, description, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, [str(user_id), course_id, course_title, action_type,
          duration_seconds, desc, datetime.now().isoformat()])

    return jsonify({"message": "Activity logged", "description": desc}), 201


@turso_activity_bp.route("/feed/<user_id>", methods=["GET"])
@jwt_required
def get_feed(user_id):
    result = execute("""
        SELECT id, course_id, course_title, action_type,
               duration_seconds, description, timestamp
        FROM activity_log
        WHERE user_id = ?
        ORDER BY timestamp DESC
        LIMIT 50
    """, [str(user_id)])

    cols = result.columns
    rows = [dict(zip(cols, r)) for r in result.rows]

    today_str     = date.today().isoformat()
    today_minutes = 0
    grouped       = {}

    for row in rows:
        ts = row["timestamp"][:10]
        row["duration_label"] = _fmt(row["duration_seconds"]) if row["duration_seconds"] > 0 else None
        row["is_today"]       = (ts == today_str)
        if ts == today_str:
            today_minutes += row["duration_seconds"] // 60
        grouped.setdefault(ts, []).append(row)

    return jsonify({"today_minutes": today_minutes, "grouped": grouped}), 200


@turso_activity_bp.route("/today/<user_id>", methods=["GET"])
@jwt_required
def today_summary(user_id):
    today_str = date.today().isoformat()
    result = execute("""
        SELECT SUM(duration_seconds) as total_secs, COUNT(*) as entries
        FROM activity_log WHERE user_id = ? AND timestamp LIKE ?
    """, [str(user_id), f"{today_str}%"])
    row        = dict(zip(result.columns, result.rows[0])) if result.rows else {}
    total_secs = row.get("total_secs") or 0
    return jsonify({
        "today_minutes": total_secs // 60,
        "today_label":   _fmt(total_secs) or "0 min",
        "entries":       row.get("entries") or 0
    }), 200
