# Chapter 3: Models, Prompts and Messages
# Section: Streaming Responses and Real-Time Output
# Language: python  |  source.md line 958
import asyncio

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

async def main():
    async with agent.run_stream('Write a story about a cat.') as response:
        async for text in response.stream_text():
            print(text, end='', flush=True)

asyncio.run(main())
