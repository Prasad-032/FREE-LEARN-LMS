"""
Turso (libSQL) database — clean schema with Firebase UID as TEXT user_id.
"""
import os
import asyncio
import libsql_client

TURSO_URL   = os.environ.get("TURSO_DATABASE_URL", "")
TURSO_TOKEN = os.environ.get("TURSO_AUTH_TOKEN", "")

if not TURSO_URL or not TURSO_TOKEN:
    raise RuntimeError(
        "TURSO_DATABASE_URL and TURSO_AUTH_TOKEN must be set as environment variables."
    )

_url = TURSO_URL.replace("libsql://", "https://")


def run_async(coro):
    try:
        loop = asyncio.get_event_loop()
        if loop.is_closed():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        return loop.run_until_complete(coro)
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        return loop.run_until_complete(coro)


def execute(sql, args=None):
    async def _exec():
        async with libsql_client.create_client(url=_url, auth_token=TURSO_TOKEN) as client:
            return await client.execute(sql, args or [])
    return run_async(_exec())


def execute_many(statements):
    async def _exec():
        async with libsql_client.create_client(url=_url, auth_token=TURSO_TOKEN) as client:
            stmts = []
            for item in statements:
                if isinstance(item, tuple):
                    stmts.append(libsql_client.Statement(item[0], item[1] if len(item) > 1 else []))
                else:
                    stmts.append(libsql_client.Statement(item))
            return await client.batch(stmts)
    return run_async(_exec())


def create_tables():
    """Create all tables. user_id is TEXT (Firebase UID) everywhere."""
    print("Creating Turso tables...")
    execute_many([
        # Courses — keyed by Firebase UID
        """CREATE TABLE IF NOT EXISTS courses (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id          TEXT NOT NULL,
            title            TEXT,
            platform         TEXT,
            link             TEXT,
            total_lessons    INTEGER DEFAULT 1,
            completed_lessons INTEGER DEFAULT 0,
            status           TEXT DEFAULT 'Not Started',
            created_at       TEXT
        )""",
        # Streaks — keyed by Firebase UID
        """CREATE TABLE IF NOT EXISTS streaks (
            user_id          TEXT PRIMARY KEY,
            current_streak   INTEGER DEFAULT 0,
            longest_streak   INTEGER DEFAULT 0,
            last_activity_date TEXT
        )""",
        # Certificates — keyed by Firebase UID
        """CREATE TABLE IF NOT EXISTS certificates (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     TEXT NOT NULL,
            name        TEXT NOT NULL,
            domain      TEXT NOT NULL,
            file_path   TEXT NOT NULL,
            file_data   TEXT,
            uploaded_at TEXT
        )""",
        # Activity log — keyed by Firebase UID
        """CREATE TABLE IF NOT EXISTS activity_log (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id          TEXT NOT NULL,
            course_id        INTEGER,
            course_title     TEXT,
            action_type      TEXT NOT NULL,
            duration_seconds INTEGER DEFAULT 0,
            description      TEXT,
            timestamp        TEXT
        )""",
        # User profiles — optional display name / email cache
        """CREATE TABLE IF NOT EXISTS user_profiles (
            uid         TEXT PRIMARY KEY,
            name        TEXT,
            email       TEXT,
            created_at  TEXT
        )""",
    ])
    print("Turso tables ready.")


def reset_tables():
    """Drop all tables and recreate. USE WITH CAUTION."""
    print("Dropping all tables...")
    execute_many([
        "DROP TABLE IF EXISTS courses",
        "DROP TABLE IF EXISTS streaks",
        "DROP TABLE IF EXISTS certificates",
        "DROP TABLE IF EXISTS activity_log",
        "DROP TABLE IF EXISTS user_profiles",
        "DROP TABLE IF EXISTS password_reset_tokens",
        "DROP TABLE IF EXISTS users",
        "DROP TABLE IF EXISTS streaks_new",
    ])
    create_tables()
    print("All tables reset.")
