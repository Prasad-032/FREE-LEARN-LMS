"""
Streak Routes — SQLite
Handles streak read and update logic.
"""
from flask import Blueprint, request, jsonify
import sys, os
from datetime import datetime, date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection

sqlite_streak_bp = Blueprint("sqlite_streak", __name__)


def _update_streak(user_id, conn):
    """
    Called after any learning activity.
    - If last_activity_date is today  → no change (already counted)
    - If last_activity_date is yesterday → increment streak
    - If older or NULL → reset to 1
    Always updates longest_streak if current > longest.
    """
    cursor = conn.cursor()
    today = date.today().isoformat()
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    cursor.execute(
        "SELECT current_streak, longest_streak, last_activity_date FROM streaks WHERE user_id = ?",
        (str(user_id),)
    )
    row = cursor.fetchone()

    if row is None:
        # First activity ever
        cursor.execute(
            "INSERT INTO streaks (user_id, current_streak, longest_streak, last_activity_date) VALUES (?,?,?,?)",
            (str(user_id), 1, 1, today)
        )
    else:
        current  = row["current_streak"]  or 0
        longest  = row["longest_streak"]  or 0
        last_day = row["last_activity_date"]

        if last_day == today:
            return  # already counted today
        elif last_day == yesterday:
            current += 1
        else:
            current = 1  # streak broken

        longest = max(longest, current)
        cursor.execute(
            "UPDATE streaks SET current_streak=?, longest_streak=?, last_activity_date=? WHERE user_id=?",
            (current, longest, today, str(user_id))
        )

    conn.commit()


# ── GET streak ────────────────────────────────────────────────────────────────
@sqlite_streak_bp.route("/<user_id>", methods=["GET"])
def get_streak(user_id):
    conn   = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT current_streak, longest_streak, last_activity_date FROM streaks WHERE user_id = ?",
        (str(user_id),)
    )
    row = cursor.fetchone()

    # Real total hours from activity_log
    cursor.execute(
        "SELECT COALESCE(SUM(duration_seconds), 0) as total FROM activity_log WHERE user_id = ?",
        (str(user_id),)
    )
    hrs_row = cursor.fetchone()
    conn.close()

    total_secs = hrs_row["total"] if hrs_row else 0
    total_hrs  = round(total_secs / 3600, 1)

    if row:
        return jsonify({
            "current_streak":     row["current_streak"]  or 0,
            "longest_streak":     row["longest_streak"]  or 0,
            "last_activity_date": row["last_activity_date"],
            "total_hours":        total_hrs
        }), 200

    return jsonify({
        "current_streak": 0, "longest_streak": 0,
        "last_activity_date": None, "total_hours": total_hrs
    }), 200
