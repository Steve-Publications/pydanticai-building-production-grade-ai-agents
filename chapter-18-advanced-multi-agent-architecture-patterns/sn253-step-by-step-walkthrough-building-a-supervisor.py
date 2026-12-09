# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: Step-by-Step Walkthrough: Building a Supervisor
# Language: python  |  source.md line 7264
async def complete_task():
    deps = SupervisorDeps(
        workers={'coder': coder, 'reviewer': reviewer, 'tester': tester}
    )

    task = (
        'Build a FastAPI endpoint that accepts a JSON payload with a list of numbers, '
        'validates it using Pydantic, calculates the mean, median and standard deviation, '
        'and returns the results. Include proper error handling and type hints.'
    )

    result = await supervisor.run(task, deps=deps)
    return result.output

import asyncio
asyncio.run(complete_task())
