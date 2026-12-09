# Chapter 14: Multimodal AI Agents
# Section: Image Generation
# Language: python  |  source.md line 5550
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext
from pydantic_ai.messages import ImageUrl
import httpx2

@dataclass
class CreativeDeps:
    dalle_api_key: str

creative_agent = Agent(
    'openai:gpt-5.6-terra',
    deps_type=CreativeDeps,
)

@creative_agent.tool
async def generate_image(ctx: RunContext[CreativeDeps], prompt: str, size: str = '1024x1024') -> ImageUrl:
    """Generate an image from a text prompt.

    Args:
        prompt: Detailed description of the image to generate
        size: Image dimensions (e.g., '1024x1024', '1024x1792')
    """
    response = await httpx2.AsyncClient().post(
        'https://api.openai.com/v1/images/generations',
        headers={
            'Authorization': f'Bearer {ctx.deps.dalle_api_key}',
            'Content-Type': 'application/json',
        },
        json={
            'model': 'gpt-image-2',
            'prompt': prompt,
            'n': 1,
            'size': size,
            'response_format': 'url',
        },
    )
    response.raise_for_status()
    data = response.json()
    return ImageUrl(url=data['data'][0]['url'])
