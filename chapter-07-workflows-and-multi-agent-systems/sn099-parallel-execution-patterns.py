# Chapter 7: Workflows and Multi-Agent Systems
# Section: Parallel Execution Patterns
# Language: python  |  source.md line 2358
import asyncio

from pydantic_ai import Agent

async def parallel_analysis(topics: list[str]):
    agents = [
        Agent('openai:gpt-5.6-terra', instructions=f'Analyze {topic}').run(topic)
        for topic in topics
    ]
    results = await asyncio.gather(*agents)
    return [r.output for r in results]

async def main():
    results = await parallel_analysis(['Python', 'Rust', 'Go'])
    for result in results:
        print(result)
