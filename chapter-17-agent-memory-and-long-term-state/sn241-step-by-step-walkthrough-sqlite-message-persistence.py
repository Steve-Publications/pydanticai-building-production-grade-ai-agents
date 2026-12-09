# Chapter 17: Agent Memory and Long-Term State
# Section: Step-by-Step Walkthrough: SQLite Message Persistence
# Language: python  |  source.md line 6772
import sqlite3
from typing import List
from pydantic_ai.messages import ModelMessage, ModelMessagesTypeAdapter

def load_history(conn: sqlite3.Connection, conversation_id: str) -> List[ModelMessage]:
    """Load conversation history from the database."""
    cursor = conn.cursor()
    cursor.execute(
        'SELECT message_data FROM messages WHERE conversation_id = ? ORDER BY created_at',
        (conversation_id,)
    )
    rows = cursor.fetchall()
    messages: List[ModelMessage] = []
    for row in rows:
        # Each row stores a JSON array of messages; concatenate across saves
        messages.extend(ModelMessagesTypeAdapter.validate_json(row[0]))
    return messages

def save_new_messages(conn: sqlite3.Connection, conversation_id: str, user_id: str, new_messages: List[ModelMessage]):
    """Save new messages to the database."""
    cursor = conn.cursor()
    # Ensure conversation exists
    cursor.execute(
        'INSERT OR IGNORE INTO conversations (conversation_id, user_id) VALUES (?, ?)',
        (conversation_id, user_id)
    )
    # ModelMessagesTypeAdapter serializes whole message lists - one row per save
    if new_messages:
        cursor.execute(
            'INSERT INTO messages (conversation_id, message_data) VALUES (?, ?)',
            (conversation_id, str(ModelMessagesTypeAdapter.dump_json(new_messages), encoding='utf-8'))
        )
    conn.commit()
