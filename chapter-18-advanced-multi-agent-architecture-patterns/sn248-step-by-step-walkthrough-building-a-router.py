# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: Step-by-Step Walkthrough: Building a Router
# Language: python  |  source.md line 7096
from pydantic import BaseModel, Field
from typing import Literal

class RoutingDecision(BaseModel):
    """Decision about which specialist should handle a request."""
    agent: Literal['billing', 'technical', 'sales', 'general'] = Field(
        description='Which specialist agent should handle this request'
    )
    urgency: Literal['low', 'medium', 'high'] = Field(
        description='Urgency level of the request'
    )
    reason: str = Field(description='Why this routing decision was made')
