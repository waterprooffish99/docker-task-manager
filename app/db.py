import sqlite3
import os

# Ensure the data folder exists
DB_FOLDER = "/app/data"
os.makedirs(DB_FOLDER, exist_ok=True)

# Database file path inside the container
DB_NAME = os.path.join(DB_FOLDER, "tasks.db")

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()
