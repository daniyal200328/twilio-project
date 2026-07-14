import sys
from database import get_connection, get_conversation_history


def safe_print(text: str):
    encoding = sys.stdout.encoding or 'utf-8'
    try:
        print(text.encode(encoding, errors='replace').decode(encoding))
    except Exception:
        print(text.encode('ascii', errors='replace').decode('ascii'))


def print_table_schema():
    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables:", [t["name"] for t in tables])

    cursor.execute("PRAGMA table_info(users);")
    print("\nUsers columns:")
    for col in cursor.fetchall():
        print(f"  {col['name']} ({col['type']})")

    cursor.execute("PRAGMA table_info(messages);")
    print("\nMessages columns:")
    for col in cursor.fetchall():
        print(f"  {col['name']} ({col['type']})")

    conn.close()


def print_all_users():
    """Print every row in the users table."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users;")
    rows = cursor.fetchall()

    print(f"\n{len(rows)} user(s) found:")
    for row in rows:
        safe_print(str(dict(row)))

    conn.close()


def print_all_messages():
    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM messages;")
    rows = cursor.fetchall()

    print(f"\n{len(rows)} message(s) found:")
    for row in rows:
        safe_print(str(dict(row)))

    conn.close()


def get_history_as_list(phone_number: str) -> list[dict]:

    if phone_number.startswith("whatsapp:"):
        phone_number = phone_number.replace("whatsapp:", "", 1)
    
    raw_history = get_conversation_history(phone_number)

    formatted_history = [
        {
            "message_content": entry["message_content"],
            "response_content": entry["response_content"]
        }
        for entry in raw_history
    ]

    return formatted_history


def print_conversation_history(phone_number: str):
    history = get_conversation_history(phone_number)

    print("\n" + "=" * 80)
    print(f" CONVERSATION HISTORY FOR: {phone_number} ".center(80, "="))
    print(f" {len(history)} message(s) found ".center(80, "="))
    print("=" * 80)

    if not history:
        print("\n   [No messages found for this user]\n")
        print("=" * 80)
        return

    for idx, entry in enumerate(history, 1):
        ts_str = entry["timestamp"]
        # Format ISO string "2026-07-13T11:39:20.439954" -> "2026-07-13 11:39:20"
        formatted_ts = ts_str.replace("T", " ").split(".")[0]

        print(f"\n[#{idx}] {formatted_ts}")
        
        # Align multiline user message
        user_lines = entry['message_content'].splitlines()
        print(f"   User: {user_lines[0] if user_lines else ''}")
        for line in user_lines[1:]:
            print(f"         {line}")
            
        # Align multiline bot response
        bot_lines = entry['response_content'].splitlines()
        print(f"   Bot : {bot_lines[0] if bot_lines else ''}")
        for line in bot_lines[1:]:
            print(f"         {line}")
            
        print("-" * 80)


if __name__ == "__main__":
    print_table_schema()
    print_all_users()
    print_all_messages()
    print_conversation_history("+923212184961")