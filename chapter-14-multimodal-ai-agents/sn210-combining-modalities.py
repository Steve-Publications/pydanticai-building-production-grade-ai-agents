# Chapter 14: Multimodal AI Agents
# Section: Combining Modalities
# Language: python  |  source.md line 5597
from dataclasses import dataclass
from pydantic import BaseModel, Field
from typing import List
from pydantic_ai import Agent, RunContext
from pydantic_ai.messages import ImageUrl, DocumentUrl

class ContentBrief(BaseModel):
    """Analysis of visual and document materials for content creation."""
    visual_theme: str = Field(description='Dominant visual style and mood')
    key_messages: List[str] = Field(description='Primary messages from the document')
    alignment_score: float = Field(ge=0, le=10, description='How well visuals match the document content')
    recommendations: List[str] = Field(description='Suggestions for improving alignment')

content_agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=ContentBrief,
    instructions=(
        'Analyze both the image and document provided. '
        'Assess how well the visual materials align with the written content.'
    ),
)

async def analyze_content_alignment(image_url: str, doc_url: str):
    result = await content_agent.run([
        (
            'Compare this promotional image with the product specification document. '
            'How well do they align? Are there discrepancies?'
        ),
        ImageUrl(url=image_url),
        DocumentUrl(url=doc_url),
    ])
    brief = result.output
    print(f'Alignment score: {brief.alignment_score}/10')
    print(f'Recommendations: {brief.recommendations}')

import asyncio
asyncio.run(analyze_content_alignment(
    'https://example.com/product-image.jpg',
    'https://example.com/product-spec.pdf'
))
