# Chapter 3: Models, Prompts and Messages
# Section: The Message Protocol: System, User and Assistant Messages
# Language: python  |  source.md line 763
import asyncio
from pydantic_ai import Agent
from pydantic_ai.messages import ImageUrl

agent = Agent('openai:gpt-5.6-terra')

async def main():
    result = await agent.run([
        'Analyze this image.',
        ImageUrl(url='https://example.com/photo.jpg'),
    ])
    print(result.output)

asyncio.run(main())
