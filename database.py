
import sqlite3

DB_NAME = "science_tutor.db"


def get_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Create conversations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create messages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id)
            REFERENCES conversations(id)
        )
    """)

    # Add summary column to existing databases if missing
    cursor.execute("PRAGMA table_info(conversations)")
    columns = [column[1] for column in cursor.fetchall()]

    if "summary" not in columns:
        cursor.execute("""
            ALTER TABLE conversations
            ADD COLUMN summary TEXT DEFAULT ''
        """)
        
    if "summary_through_id" not in columns:
        cursor.execute("""
            ALTER TABLE conversations
            ADD COLUMN summary_through_id INTEGER DEFAULT 0
        """)

    connection.commit()
    connection.close()


def create_conversation(title="New Chat"):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO conversations (title) VALUES (?)",
        (title,)
    )

    conversation_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return conversation_id


def save_message(conversation_id, role, content):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO messages (conversation_id, role, content)
        VALUES (?, ?, ?)
        """,
        (conversation_id, role, content)
    )

    connection.commit()
    connection.close()


def get_all_conversations():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM conversations
        ORDER BY id DESC
    """)

    conversations = cursor.fetchall()
    connection.close()

    return conversations


def get_messages(conversation_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content, created_at
        FROM messages
        WHERE conversation_id = ?
        ORDER BY id ASC
    """, (conversation_id,))

    messages = cursor.fetchall()
    connection.close()

    return messages


def rename_conversation(conversation_id, new_title):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE conversations SET title = ? WHERE id = ?",
        (new_title, conversation_id)
    )

    connection.commit()
    connection.close()


def delete_conversation(conversation_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM messages WHERE conversation_id = ?",
        (conversation_id,)
    )

    cursor.execute(
        "DELETE FROM conversations WHERE id = ?",
        (conversation_id,)
    )

    connection.commit()
    connection.close()


# Long-term conversation memory functions

def get_conversation_summary(conversation_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT summary FROM conversations WHERE id = ?",
        (conversation_id,)
    )

    result = cursor.fetchone()
    connection.close()

    return result[0] if result and result[0] else ""


def update_conversation_summary(conversation_id, summary):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE conversations SET summary = ? WHERE id = ?",
        (summary, conversation_id)
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully!")


def get_memory_data(conversation_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT summary, summary_through_id
        FROM conversations
        WHERE id = ?
        """,
        (conversation_id,)
    )

    result = cursor.fetchone()
    connection.close()

    if result:
        return result[0] or "", result[1] or 0

    return "", 0


def get_messages_after(conversation_id, message_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, role, content
        FROM messages
        WHERE conversation_id = ? AND id > ?
        ORDER BY id ASC
        """,
        (conversation_id, message_id)
    )

    messages = cursor.fetchall()
    connection.close()

    return messages


def update_conversation_memory(conversation_id, summary, last_message_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE conversations
        SET summary = ?, summary_through_id = ?
        WHERE id = ?
        """,
        (summary, last_message_id, conversation_id)
    )

    connection.commit()
    connection.close()
