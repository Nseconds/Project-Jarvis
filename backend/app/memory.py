import sqlite3
from typing import List, Dict, Any

class JarvisMemory:
    def __init__(self, db_path: str = "jarvis_memory.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._init_tables()

    def _init_tables(self):
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS preferences (
                    key TEXT PRIMARY KEY,
                    value TEXT
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS conversation_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT,
                    content TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def set_pref(self, key: str, value: str):
        with self.conn:
            self.conn.execute("INSERT OR REPLACE INTO preferences VALUES (?, ?)", (key, value))

    def get_pref(self, key: str) -> str:
        cursor = self.conn.cursor()
        cursor.execute("SELECT value FROM preferences WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row[0] if row else None

    def log_message(self, role: str, content: str):
        with self.conn:
            self.conn.execute("INSERT INTO conversation_history (role, content) VALUES (?, ?)", (role, content))