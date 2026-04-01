"""
Streak Routes — Turso DB (production)
"""
from flask import Blueprint, jsonify
import sys, os
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute

turso_streak_bp = Blueprint("turso_streak", __name__)


def _update_streak_turso(user_id):
    """Update streak in Turso after any learning activity."""
    today     = date.today().isoformat()
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    result = execute(
        "SELECT current_streak, longest_streak, last_activity_date FROM streaks WHERE user_id = ?",
        [str(user_id)]
    )

    if not result.rows:
        execute(
            "INSERT INTO streaks (user_id, current_streak, longest_streak, last_activity_date) VALUES (?,?,?,?)",
            [str(user_id), 1, 1, today]
        )
        return

    row      = dict(zip(result.columns, result.rows[0]))
    current  = row.get("current_streak")  or 0
    longest  = row.get("longest_streak")  or 0
    last_day = row.get("last_activity_date")

    if last_day == today:
        return
    elif last_day == yesterday:
        current += 1
    else:
        current = 1

    longest = max(longest, current)
    execute(
        "UPDATE streaks SET current_streak=?, longest_streak=?, last_activity_date=? WHERE user_id=?",
        [current, longest, today, str(user_id)]
    )


# ── GET streak ────────────────────────────────────────────────────────────────
@turso_streak_bp.route("/<user_id>", methods=["GET"])
def get_streak(user_id):
    result = execute(
        "SELECT current_streak, longest_streak, last_activity_date FROM streaks WHERE user_id = ?",
        [str(user_id)]
    )

    hrs_result = execute(
        "SELECT COALESCE(SUM(duration_seconds), 0) as total FROM activity_log WHERE user_id = ?",
        [str(user_id)]
    )

    total_secs = 0
    if hrs_result.rows:
        total_secs = hrs_result.rows[0][0] or 0
    total_hrs = round(total_secs / 3600, 1)

    if result.rows:
        row = dict(zip(result.columns, result.rows[0]))
        return jsonify({
            "current_streak":     row.get("current_streak")  or 0,
            "longest_streak":     row.get("longest_streak")  or 0,
            "last_activity_date": row.get("last_activity_date"),
            "total_hours":        total_hrs
        }), 200

    return jsonify({
        "current_streak": 0, "longest_streak": 0,
        "last_activity_date": None, "total_hours": total_hrs
    }), 200
