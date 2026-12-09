# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Installation and Quick Start
# Language: python  |  source.md line 6303
import os
import asyncio
from pydantic_ai import Agent

os.environ['OPENAI_API_KEY'] = 'your-api-key'

# Define your agent with instructions and tools as usual
agent = Agent(
    instructions=(
        'You are a helpful customer support agent. '
        'Be concise and friendly. Check order status or answer questions '
        'about our products.'
    ),
)

# Define tools exactly as you would for a text agent
@agent.tool_plain
def check_order_status(order_id: str) -> str:
    """Look up the status of an order by its ID."""
    # Query your database or order management system
    statuses = {
        'ORD-001': 'Shipped, arriving tomorrow',
        'ORD-002': 'Processing, will ship in 2 days',
    }
    return statuses.get(order_id, 'Order not found.')

# Start the real-time conversation
async def main():
    async with agent.realtime('openai:gpt-realtime').session() as session:
        # The session manages the WebSocket/WebRTC connection
        # User audio flows through automatically
        # You can monitor events, send messages, etc.
        print('Real-time session started. Speak to the agent.')
        # Session stays open until close() is called or connection drops
        await asyncio.Event().wait()

asyncio.run(main())
