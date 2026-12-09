# Chapter 13: RAG and Knowledge Integration
# Section: Structured Output for Citations
# Language: python  |  source.md line 5280
from pydantic import BaseModel, Field
from typing import List

class SourceReference(BaseModel):
    """A citation for information used in the answer."""
    source: str = Field(description='Document or source name')
    section: str = Field(description='Section title or page')
    quote: str = Field(description='Relevant excerpt from the source')

class RagResponse(BaseModel):
    """A response grounded in retrieved documents with citations."""
    answer: str = Field(description='The answer to the user question, based on retrieved documents')
    confidence: float = Field(description='Confidence in the answer (0.0 to 1.0)')
    sources: List[SourceReference] = Field(description='Sources used to construct the answer')
    needs_research: bool = Field(description='Whether additional information would improve the answer')
