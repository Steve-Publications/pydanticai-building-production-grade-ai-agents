# Chapter 14: Multimodal AI Agents
# Section: PydanticAI's Multimodal Input Types
# Language: python  |  source.md line 5362
from pydantic_ai import Agent
from pydantic_ai.messages import ImageUrl

agent = Agent('openai:gpt-5.6-terra', instructions='Analyze images and provide insights.')

async def analyze_image():
    result = await agent.run([
        'What objects are visible in this image? List them with descriptions.',
        ImageUrl(url='https://example.com/sample-image.jpg'),
    ])
    print(result.output)

import asyncio
asyncio.run(analyze_image())
