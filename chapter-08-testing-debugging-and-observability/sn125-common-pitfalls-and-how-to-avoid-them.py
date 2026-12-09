# Chapter 8: Testing, Debugging and Observability
# Section: Common Pitfalls and How to Avoid Them
# Language: python  |  source.md line 3084
import asyncio

from pydantic_ai.models.test import TestModel

async def main():
    with agent.override(model=TestModel(), native_tools=[]):
        result = await agent.run('Hello')
        print(result.output)

asyncio.run(main())
