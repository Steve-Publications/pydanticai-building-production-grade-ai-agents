# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: The Agent Model: Lifecycle and State
# Language: python  |  source.md line 1984
import asyncio

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

async def main():
    async with agent:
        result = await agent.run('Hello')
        print(result.output)

asyncio.run(main())
