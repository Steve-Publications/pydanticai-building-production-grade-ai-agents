# Chapter 17: Agent Memory and Long-Term State
# Section: Step-by-Step Walkthrough: Semantic Memory with Hindsight
# Language: python  |  source.md line 6887
from pydantic import BaseModel, Field
from typing import List
from pydantic_ai import Agent

class ExtractedMemory(BaseModel):
    """A memory extracted from conversation."""
    fact: str = Field(description='A factual statement about the user or their preferences')
    category: str = Field(description='Category: preference, fact, goal, constraint, decision')
    confidence: float = Field(ge=0.0, le=1.0, description='How confident we are this is accurate')

class MemoryExtraction(BaseModel):
    """Memories to extract from a conversation."""
    memories: List[ExtractedMemory] = Field(description='List of extracted memories')

extractor = Agent(
    'openai:gpt-5.6-terra',
    output_type=MemoryExtraction,
    instructions=(
        'Extract key facts, preferences and decisions from this conversation. '
        'Only extract information that is explicitly stated or clearly implied. '
        'Do not infer or hallucinate facts. Format each memory as a concise factual '
        'statement about the user.'
    ),
)
