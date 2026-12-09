# Chapter 9: Performance Optimization and Scaling
# Section: Batching and Parallelism
# Language: python  |  source.md line 3328
import asyncio
from concurrent.futures import ThreadPoolExecutor
from pydantic_ai import Agent

executor = ThreadPoolExecutor(max_workers=16)
agent = Agent('openai:gpt-5.6-terra')

async def main():
    with Agent.using_thread_executor(executor):
        result = await agent.run('Hello')
    print(result.output)

asyncio.run(main())
