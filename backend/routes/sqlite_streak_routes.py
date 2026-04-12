"""
Streak Routes — SQLite
Handles streak read and update logic.
"""
from flask import Blueprint, request, jsonify
import sys, os
from datetime import datetime, date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import get_db_connection
from jwt_utils import jwt_required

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
@jwt_required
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


# ── Public endpoint (no auth) ─────────────────────────────────────────────────
@sqlite_streak_bp.route("/public/<user_id>", methods=["GET"])
def public_streak(user_id):
    """Returns public streak + hours + name — no auth required."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Try SQLite users table first (integer id match)
    cursor.execute("SELECT name FROM users WHERE id = ? OR id = CAST(? AS INTEGER)",
                   (str(user_id), str(user_id)))
    user_row = cursor.fetchone()
    name = user_row["name"] if user_row else ""

    # If not found in SQLite (Firebase UID used), try Turso user_profiles
    if not name:
        try:
            from turso_models import execute as turso_exec
            result = turso_exec(
                "SELECT name FROM user_profiles WHERE uid = ?", [str(user_id)]
            )
            if result.rows:
                name = result.rows[0][0] or ""
        except Exception:
            pass

    # If still no name, use stored user_name from localStorage via courses table
    if not name:
        cursor.execute(
            "SELECT user_id FROM courses WHERE user_id = ? LIMIT 1", (str(user_id),)
        )
        # name stays empty — profile will show "Learner" as fallback

    cursor.execute(
        "SELECT current_streak, longest_streak, last_activity_date FROM streaks WHERE user_id = ?",
        (str(user_id),)
    )
    streak_row = cursor.fetchone()

    cursor.execute(
        "SELECT COALESCE(SUM(duration_seconds), 0) as total FROM activity_log WHERE user_id = ?",
        (str(user_id),)
    )
    hrs_row = cursor.fetchone()
    conn.close()

    total_hrs = round((hrs_row["total"] if hrs_row else 0) / 3600, 1)

    return jsonify({
        "name":               name,
        "current_streak":     streak_row["current_streak"] if streak_row else 0,
        "longest_streak":     streak_row["longest_streak"] if streak_row else 0,
        "last_activity_date": streak_row["last_activity_date"] if streak_row else None,
        "total_hours":        total_hrs
    }), 200
