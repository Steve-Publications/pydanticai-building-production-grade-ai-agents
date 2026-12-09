# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: The Swarm Pattern
# Language: python  |  source.md line 7301
import asyncio
from collections import deque

from pydantic_ai import Agent

async def swarm_process(task_queue: deque, worker_agent: Agent, worker_id: int):
    """A worker that pulls tasks from a shared queue."""
    while task_queue:
        task = task_queue.popleft()
        try:
            result = await worker_agent.run(task)
            print(f'Worker {worker_id} completed: {task[:50]}...')
            print(f'  Result: {result.output[:100]}...')
        except Exception as e:
            print(f'Worker {worker_id} failed on task: {e}')

async def run_swarm(tasks: list[str], num_workers: int = 5):
    """Run multiple workers in parallel on a task queue."""
    # Create specialized agent for the worker task
    worker = Agent(
        'openai:gpt-5.6-luna',
        instructions='Process each task independently and provide a concise result.',
    )

    task_queue = deque(tasks)
    workers = [
        asyncio.create_task(swarm_process(task_queue, worker, i))
        for i in range(num_workers)
    ]

    await asyncio.gather(*workers)

asyncio.run(run_swarm([
    'Summarize the key points about Python async programming.',
    'Summarize the key points about Python type hints.',
    'Summarize the key points about Python decorators.',
    'Summarize the key points about Python dataclasses.',
    'Summarize the key points about Python context managers.',
]))
