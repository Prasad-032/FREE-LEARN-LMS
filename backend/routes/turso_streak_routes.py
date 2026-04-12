"""
Streak Routes — Turso DB (production)
"""
from flask import Blueprint, jsonify
import sys, os
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from turso_models import execute
from jwt_utils import jwt_required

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
@jwt_required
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


# ── Public endpoint (no auth) ─────────────────────────────────────────────────
@turso_streak_bp.route("/public/<user_id>", methods=["GET"])
def public_streak(user_id):
    """Returns public streak + hours + name — no auth required."""
    # user_profiles is the correct Turso table (Firebase UID as uid)
    try:
        user_res = execute(
            "SELECT name FROM user_profiles WHERE uid = ?", [str(user_id)]
        )
        name = user_res.rows[0][0] if user_res.rows else ""
    except Exception:
        name = ""

    streak_res = execute(
        "SELECT current_streak, longest_streak, last_activity_date FROM streaks WHERE user_id = ?",
        [str(user_id)]
    )
    hrs_res = execute(
        "SELECT COALESCE(SUM(duration_seconds), 0) as total FROM activity_log WHERE user_id = ?",
        [str(user_id)]
    )

    total_hrs = round((hrs_res.rows[0][0] if hrs_res.rows else 0) / 3600, 1)

    if streak_res.rows:
        row = dict(zip(streak_res.columns, streak_res.rows[0]))
        return jsonify({
            "name":               name,
            "current_streak":     row.get("current_streak") or 0,
            "longest_streak":     row.get("longest_streak") or 0,
            "last_activity_date": row.get("last_activity_date"),
            "total_hours":        total_hrs
        }), 200

    return jsonify({
        "name": name, "current_streak": 0,
        "longest_streak": 0, "last_activity_date": None, "total_hours": total_hrs
    }), 200
