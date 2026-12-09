# Chapter 17: Agent Memory and Long-Term State
# Section: Step-by-Step Walkthrough: SQLite Message Persistence
# Language: python  |  source.md line 6810
from pydantic_ai import Agent
import uuid

agent = Agent('openai:gpt-5.6-terra', instructions='You are a helpful assistant.')
conn = init_db()

async def chat(user_id: str, message: str, conversation_id: str | None = None):
    # Create or use existing conversation
    if not conversation_id:
        conversation_id = str(uuid.uuid4())

    # Load history
    history = load_history(conn, conversation_id)

    # Run agent with history
    result = await agent.run(message, message_history=history)

    # Save new messages
    save_new_messages(conn, conversation_id, user_id, result.new_messages())

    return {
        'conversation_id': conversation_id,
        'response': result.output,
    }

import asyncio
asyncio.run(chat('user-123', 'Hello, my name is Bob!'))
