# Chapter 9: Performance Optimization and Scaling
# Section: Batching and Parallelism
# Language: python  |  source.md line 3252
import asyncio

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

async def batch_analyze(items: list[str]):
    results = await asyncio.gather(
        *(agent.run(item) for item in items)
    )
    return [r.output for r in results]

async def main():
    outputs = await batch_analyze(['Python', 'Rust', 'Go'])
    print(outputs)

asyncio.run(main())
