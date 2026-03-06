import sqlite3
import os

DB_PATH = os.getenv("EVAL_DB_PATH", "eval.db")


def get_conn():
    """Return a sqlite3 connection to the evaluation database."""
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create the necessary tables if they don't exist."""
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS responses (
        id INTEGER PRIMARY KEY,
        question TEXT,
        expected_answer TEXT,
        model_name TEXT,
        model_answer TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS evaluations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        response_id INTEGER,
        score INTEGER,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()
