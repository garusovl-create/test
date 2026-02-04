import sqlite3
import json
from datetime import date, timedelta
from config import DB_PATH

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_conn() as conn:
        with open("db/schema.sql", encoding="utf-8") as f:
            conn.executescript(f.read())

def upsert_user(user_id, language):
    with get_conn() as conn:
        conn.execute("""
        INSERT INTO users (user_id, language)
        VALUES (?, ?)
        ON CONFLICT(user_id) DO UPDATE SET language=excluded.language
        """, (user_id, language))

def get_user_language(user_id):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT language FROM users WHERE user_id=?",
            (user_id,)
        ).fetchone()
    return row[0] if row else "en"

def get_user_level(user_id):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT level FROM users WHERE user_id=?",
            (user_id,)
        ).fetchone()
    return row[0] if row else "A1"

def save_daily_task(user_id, question, options, correct_index):
    with get_conn() as conn:
        conn.execute("""
        INSERT INTO daily_tasks (user_id, question, options, correct_index)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(user_id) DO UPDATE SET
            question=excluded.question,
            options=excluded.options,
            correct_index=excluded.correct_index,
            created_at=CURRENT_TIMESTAMP
        """, (user_id, question, json.dumps(options, ensure_ascii=False), correct_index))

def get_daily_task(user_id):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT question, options, correct_index FROM daily_tasks WHERE user_id=?",
            (user_id,)
        ).fetchone()
    if not row:
        return None
    q, opts, idx = row
    return q, json.loads(opts), idx

def delete_daily_task(user_id):
    with get_conn() as conn:
        conn.execute("DELETE FROM daily_tasks WHERE user_id=?", (user_id,))

def add_xp(user_id, amount):
    with get_conn() as conn:
        conn.execute("UPDATE users SET xp = xp + ? WHERE user_id=?", (amount, user_id))

def update_level(user_id):
    with get_conn() as conn:
        xp = conn.execute(
            "SELECT xp FROM users WHERE user_id=?",
            (user_id,)
        ).fetchone()[0]

        if xp >= 300:
            level = "B1"
        elif xp >= 150:
            level = "A2"
        else:
            level = "A1"

        conn.execute("UPDATE users SET level=? WHERE user_id=?", (level, user_id))

def update_streak(user_id):
    today = date.today()
    with get_conn() as conn:
        row = conn.execute(
            "SELECT last_visit, streak FROM users WHERE user_id=?",
            (user_id,)
        ).fetchone()

        if not row:
            conn.execute(
                "INSERT INTO users (user_id, last_visit, streak) VALUES (?, ?, 1)",
                (user_id, today)
            )
            return

        last_visit, streak = row
        last_visit = date.fromisoformat(last_visit) if last_visit else None

        if last_visit == today:
            return
        elif last_visit == today - timedelta(days=1):
            streak += 1
        else:
            streak = 1

        conn.execute(
            "UPDATE users SET streak=?, last_visit=? WHERE user_id=?",
            (streak, today, user_id)
        )

def get_progress(user_id):
    with get_conn() as conn:
        return conn.execute(
            "SELECT xp, streak, level FROM users WHERE user_id=?",
            (user_id,)
        ).fetchone() or (0, 0, "A1")

def reset_user(user_id):
    with get_conn() as conn:
        conn.execute("""
        UPDATE users
        SET xp = 0,
            level = 'A1',
            streak = 0,
            last_visit = NULL
        WHERE user_id = ?
        """, (user_id,))
