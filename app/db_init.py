"""Create a local demo database with a few users."""
import sqlite3

from app.config import DB_PATH

USERS = [
    (1, "alice", "alice@example.com"),
    (2, "bob", "bob@example.com"),
    (3, "carol", "carol@example.com"),
]

if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    conn.executemany("INSERT OR REPLACE INTO users VALUES (?, ?, ?)", USERS)
    conn.commit()
    conn.close()
    print(f"Seeded {len(USERS)} users into {DB_PATH}")
