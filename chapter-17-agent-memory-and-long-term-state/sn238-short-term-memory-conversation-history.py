# Chapter 17: Agent Memory and Long-Term State
# Section: Short-Term Memory: Conversation History
# Language: python  |  source.md line 6679
import asyncio
from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra', instructions='You are a helpful assistant.')

async def main():
    # First turn
    result1 = await agent.run('My name is Alice. I am planning a trip to Japan.')
    print(result1.output)

    # Second turn with history
    result2 = await agent.run(
        'What are some good restaurants in Tokyo?',
        message_history=result1.new_messages(),  # Pass previous messages
    )
    print(result2.output)  # Agent remembers Alice is planning a Japan trip

    # Third turn with full history
    result3 = await agent.run(
        'How about vegetarian options?',
        message_history=result2.new_messages(),
    )
    print(result3.output)  # Agent remembers context from all previous turns

asyncio.run(main())
