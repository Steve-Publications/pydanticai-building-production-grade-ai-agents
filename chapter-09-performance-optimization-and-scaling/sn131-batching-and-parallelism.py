# Chapter 9: Performance Optimization and Scaling
# Section: Batching and Parallelism
# Language: python  |  source.md line 3274
import asyncio

from pydantic_ai import Agent
from pydantic_ai.capabilities import BatchModelRequests

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[BatchModelRequests()],
)

async def main():
    items = ['Summarize report A', 'Summarize report B', 'Summarize report C']
    # Runs started together in one process share a batch - start them with gather,
    # never write your own submit-and-poll loop: a waiting request suspends the turn
    # through the agent graph and resumes when the batch result arrives.
    results = await asyncio.gather(*(agent.run(item) for item in items))
    return [r.output for r in results]

asyncio.run(main())
