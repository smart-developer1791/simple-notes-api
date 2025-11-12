import sqlite3
import os
import tempfile

# Database file stored in a temporary directory.
# This is fine for demo/testing purposes (e.g., on Render or Vercel).
# For production, replace this with a persistent path or external database.
DB_PATH = os.path.join(tempfile.gettempdir(), "notes.db")

def init_db():
    """
    Initialize the SQLite database.
    Creates the `notes` table if it doesn't already exist.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            tags TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_note(title: str, content: str, tags: str):
    """
    Insert a new note into the database.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO notes (title, content, tags) VALUES (?, ?, ?)", (title, content, tags))
    conn.commit()
    conn.close()

def get_notes():
    """
    Retrieve all notes, sorted by newest first.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id, title, content, tags, created_at FROM notes ORDER BY created_at DESC")
    notes = cur.fetchall()
    conn.close()
    return notes

# Initialize the database automatically when this module is imported
init_db()
