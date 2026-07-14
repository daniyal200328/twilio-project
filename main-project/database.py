import sqlite3
from datetime import datetime

DB_NAME = "chatbot.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone_number TEXT UNIQUE NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            message_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            message_content TEXT NOT NULL,
            response_content TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
        )
    """)

    conn.commit()
    conn.close()


def get_or_create_user(phone_number: str) -> int:
    
    if phone_number.startswith("whatsapp:"):
        phone_number = phone_number.replace("whatsapp:", "", 1)

    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT user_id FROM users WHERE phone_number = ?", (phone_number,))
    row = cursor.fetchone()

    if row is not None:
        user_id = row["user_id"]
    else:
        created_at = datetime.utcnow().isoformat()
        cursor.execute(
            "INSERT INTO users (phone_number, created_at) VALUES (?, ?)",
            (phone_number, created_at)
        )
        conn.commit()
        user_id = cursor.lastrowid

    conn.close()
    return user_id


def save_message(user_id: int, message_content: str, response_content: str) -> None:
    """Insert a new message + response pair, linked to a user."""
    conn = get_connection()
    cursor = conn.cursor()

    timestamp = datetime.utcnow().isoformat()

    cursor.execute(
        """
        INSERT INTO messages (user_id, message_content, response_content, timestamp)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, message_content, response_content, timestamp)
    )

    conn.commit()
    conn.close()


def get_conversation_history(phone_number: str) -> list[dict]:
    """Retrieve all messages for a given phone number, oldest first."""
    if phone_number.startswith("whatsapp:"):
        phone_number = phone_number.replace("whatsapp:", "", 1)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT messages.message_content, messages.response_content, messages.timestamp
        FROM messages
        JOIN users ON messages.user_id = users.user_id
        WHERE users.phone_number = ?
        ORDER BY messages.timestamp ASC
        """,
        (phone_number,)
    )

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]