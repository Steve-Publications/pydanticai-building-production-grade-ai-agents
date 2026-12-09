# Chapter 2: Foundations of PydanticAI
# Section: Fallback Models for Resilience
# Language: python  |  source.md line 659
import asyncio

async def main():
    try:
        result = await agent.run('Hello')
    except ExceptionGroup as eg:
        for e in eg.exceptions:
            print(f'Failed with: {type(e).__name__}: {e}')

asyncio.run(main())
