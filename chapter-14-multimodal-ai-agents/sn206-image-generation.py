# Chapter 14: Multimodal AI Agents
# Section: Image Generation
# Language: python  |  source.md line 5500
from pydantic_ai import Agent
from pydantic_ai.capabilities import ImageGeneration

creative_agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[ImageGeneration()],
    instructions='When asked to create an image, generate it directly.',
)

async def generate_image():
    result = await creative_agent.run('Generate an image of a futuristic city skyline at sunset.')
    print(result.output)

import asyncio
asyncio.run(generate_image())
