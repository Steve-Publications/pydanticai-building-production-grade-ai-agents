# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6349
from dataclasses import dataclass
from pydantic_ai import Agent, RunContext

@dataclass
class VoiceAgentDeps:
    """Dependencies for the customer service voice agent."""
    customer_id: str | None = None
    order_db: object = None  # Your order database client
    product_knowledge: object = None  # Product information source

# Model is specified when creating the realtime session
agent = Agent(
    deps_type=VoiceAgentDeps,
    instructions=(
        'You are an expert customer service representative for Acme Corp. '
        'Always be polite, concise and helpful. When you need to look up '
        'information, use the available tools. Never fabricate order details '
        'or product information.'
    ),
)
