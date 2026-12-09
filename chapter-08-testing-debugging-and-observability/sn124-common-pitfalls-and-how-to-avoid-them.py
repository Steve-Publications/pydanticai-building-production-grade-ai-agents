# Chapter 8: Testing, Debugging and Observability
# Section: Common Pitfalls and How to Avoid Them
# Language: python  |  source.md line 3061
import asyncio

from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel

agent = Agent('openai:gpt-5.6-terra')
test_deps = {'user': 'test'}

async def main():
    # WRONG: deps are lost during override
    with agent.override(model=TestModel()):
        result = await agent.run('Hello')  # agent runs with default deps

    # CORRECT: preserve deps in override
    with agent.override(model=TestModel(), deps=test_deps):
        result = await agent.run('Hello', deps=test_deps)

asyncio.run(main())
