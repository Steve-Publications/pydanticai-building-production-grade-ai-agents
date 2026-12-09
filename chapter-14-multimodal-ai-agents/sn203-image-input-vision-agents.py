# Chapter 14: Multimodal AI Agents
# Section: Image Input: Vision Agents
# Language: python  |  source.md line 5385
from pydantic import BaseModel, Field
from typing import List
from pydantic_ai import Agent
from pydantic_ai.messages import ImageUrl

class PersonInImage(BaseModel):
    """A person detected in an image."""
    position_description: str = Field(description='Where in the image, e.g., "left side", "center"')
    activity: str = Field(description='What they appear to be doing')
    clothing_description: str = Field(description='Visible clothing or distinguishing features')

class ImageAnalysis(BaseModel):
    """Structured analysis of an image."""
    setting: str = Field(description='Where the image appears to be taken')
    lighting: str = Field(description='Lighting conditions: indoor, outdoor, natural, artificial')
    objects_detected: List[str] = Field(description='Key objects visible in the image')
    people: List[PersonInImage] = Field(description='People detected in the image')
    sentiment: str = Field(description='Overall mood or feeling of the image')
    quality_score: float = Field(ge=0, le=10, description='Image quality on a scale of 0-10')

vision_agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=ImageAnalysis,
    instructions='Analyze the image carefully and provide detailed structured information.',
)

async def analyze_image(image_url: str) -> ImageAnalysis:
    result = await vision_agent.run([
        'Analyze this image in detail.',
        ImageUrl(url=image_url),
    ])
    return result.output

import asyncio
asyncio.run(analyze_image('https://example.com/image.jpg'))
