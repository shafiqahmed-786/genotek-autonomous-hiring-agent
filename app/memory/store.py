import sqlite3
from datetime import datetime

DB_NAME = "hiring_memory.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_email TEXT,
            score INTEGER,
            tier TEXT,
            strikes INTEGER,
            created_at TEXT
        )
        """
    )

    conn.commit()
    conn.close()



def log_candidate(email: str, score: int, tier: str, strikes: int):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO interactions (candidate_email, score, tier, strikes, created_at) VALUES (?, ?, ?, ?, ?)",
        (email, score, tier, strikes, datetime.utcnow().isoformat())
    )

    conn.commit()
    conn.close()