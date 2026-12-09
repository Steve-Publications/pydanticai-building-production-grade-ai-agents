# Chapter 2: Foundations of PydanticAI
# Section: HTTP Client Lifecycle and Resource Management
# Language: python  |  source.md line 577
import asyncio
from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

async def main():
    async with agent:
        result = await agent.run('Hello')
        print(result.output)

asyncio.run(main())
