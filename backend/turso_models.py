"""
Turso (libSQL) database connection and table creation.
Uses libsql-client which connects over HTTP - no Rust/native driver needed.
"""
import os
import asyncio
import libsql_client

# Read from environment variables — set these in Render dashboard
TURSO_URL   = os.environ.get("TURSO_DATABASE_URL", "")
TURSO_TOKEN = os.environ.get("TURSO_AUTH_TOKEN", "")

if not TURSO_URL or not TURSO_TOKEN:
    raise RuntimeError(
        "TURSO_DATABASE_URL and TURSO_AUTH_TOKEN must be set as environment variables. "
        "Set them in your Render dashboard under Environment."
    )

# libsql-client requires https:// not libsql://
_url = TURSO_URL.replace("libsql://", "https://")


def run_async(coro):
    """Run an async coroutine synchronously."""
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
    """Execute a single SQL statement and return results."""
    async def _exec():
        async with libsql_client.create_client(url=_url, auth_token=TURSO_TOKEN) as client:
            if args:
                result = await client.execute(sql, args)
            else:
                result = await client.execute(sql)
            return result
    return run_async(_exec())


def execute_many(statements):
    """Execute multiple SQL statements in a batch (list of (sql, args) tuples)."""
    async def _exec():
        async with libsql_client.create_client(url=_url, auth_token=TURSO_TOKEN) as client:
            stmts = []
            for item in statements:
                if isinstance(item, tuple):
                    stmts.append(libsql_client.Statement(item[0], item[1] if len(item) > 1 else []))
                else:
                    stmts.append(libsql_client.Statement(item))
            results = await client.batch(stmts)
            return results
    return run_async(_exec())


def create_tables():
    """Create all required tables in Turso if they don't exist."""
    print("Creating tables in Turso...")

    statements = [
        """CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TEXT
        )""",
        """CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            title TEXT,
            platform TEXT,
            link TEXT,
            total_lessons INTEGER,
            completed_lessons INTEGER DEFAULT 0,
            status TEXT,
            created_at TEXT
        )""",
        """CREATE TABLE IF NOT EXISTS streaks (
            user_id TEXT PRIMARY KEY,
            current_streak INTEGER DEFAULT 0,
            longest_streak INTEGER DEFAULT 0,
            last_activity_date TEXT
        )""",
        """CREATE TABLE IF NOT EXISTS certificates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            name TEXT NOT NULL,
            domain TEXT NOT NULL,
            file_path TEXT NOT NULL,
            file_data TEXT,
            uploaded_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )""",
        """CREATE TABLE IF NOT EXISTS activity_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            course_id INTEGER,
            course_title TEXT,
            action_type TEXT NOT NULL,
            duration_seconds INTEGER DEFAULT 0,
            description TEXT,
            timestamp TEXT
        )""",
        """CREATE TABLE IF NOT EXISTS password_reset_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token TEXT UNIQUE NOT NULL,
            expires_at TEXT NOT NULL,
            used INTEGER DEFAULT 0
        )""",
    ]

    execute_many(statements)

    # ── Migration: ensure streaks.user_id is TEXT (Firebase UIDs are strings) ──
    try:
        execute("CREATE TABLE IF NOT EXISTS streaks_new (user_id TEXT PRIMARY KEY, current_streak INTEGER DEFAULT 0, longest_streak INTEGER DEFAULT 0, last_activity_date TEXT)")
        execute("INSERT OR IGNORE INTO streaks_new SELECT CAST(user_id AS TEXT), current_streak, longest_streak, last_activity_date FROM streaks")
        execute("DROP TABLE IF EXISTS streaks")
        execute("ALTER TABLE streaks_new RENAME TO streaks")
    except Exception as e:
        print(f"Streak migration note: {e}")

    print("Turso tables created successfully!")
