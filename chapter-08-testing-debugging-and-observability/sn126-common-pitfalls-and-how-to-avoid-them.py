# Chapter 8: Testing, Debugging and Observability
# Section: Common Pitfalls and How to Avoid Them
# Language: python  |  source.md line 3099
import asyncio

from pydantic_ai import Agent, capture_run_messages
from pydantic_ai.models.test import TestModel

agent = Agent('openai:gpt-5.6-terra')

async def main():
    with capture_run_messages() as messages:
        try:
            result = await agent.run('Hello')
        except Exception:
            print('Partial messages:', messages)  # Includes interrupted state
            raise

asyncio.run(main())
