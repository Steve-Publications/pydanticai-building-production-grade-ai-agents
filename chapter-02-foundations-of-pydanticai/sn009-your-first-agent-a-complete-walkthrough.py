# Chapter 2: Foundations of PydanticAI
# Section: Your First Agent: A Complete Walkthrough
# Language: python  |  source.md line 249
import asyncio

from pydantic_ai import Agent

# Fresh agent: the walkthrough agent above is bound to a closed sync loop.
async def stream_example():
    agent = Agent('openai:gpt-5.6-terra')
    async with agent.run_stream('Write a short poem about Python.') as stream:
        async for text in stream.stream_text(delta=True):
            print(text, end='', flush=True)
    # After the stream completes, access the full result
    print(f'\n\nUsed {stream.usage.input_tokens} input tokens')

asyncio.run(stream_example())
