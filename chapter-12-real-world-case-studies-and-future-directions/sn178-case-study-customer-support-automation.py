# Chapter 12: Real-World Case Studies and Future Directions
# Section: Case Study: Customer Support Automation
# Language: python  |  source.md line 4400
from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel
from pydantic_ai import Agent, ModelRetry, RunContext

class SupportResponse(BaseModel):
    response: str
    category: Literal['order', 'billing', 'product', 'general']
    confidence: float
    escalate: bool

# Define the dependency class used by the support agent
@dataclass
class SupportDeps:
    """Dependencies injected into the customer support agent."""
    db: object  # Database connection or client for order lookups
    kb: object  # Knowledge base client for article searches

support_agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=SupportResponse,
    deps_type=SupportDeps,
    retries=3,
)

@support_agent.tool
def lookup_order(ctx: RunContext[SupportDeps], order_id: str) -> dict:
    """Look up an order by ID."""
    return ctx.deps.db.get_order(order_id)

@support_agent.tool
def search_knowledge_base(ctx: RunContext[SupportDeps], query: str) -> list[dict]:
    """Search the knowledge base for relevant articles."""
    return ctx.deps.kb.search(query)

@support_agent.output_validator
def validate_confidence(ctx: RunContext[object], data: SupportResponse) -> SupportResponse:
    if data.confidence < 0.5:
        raise ModelRetry('Confidence too low')
    return data
