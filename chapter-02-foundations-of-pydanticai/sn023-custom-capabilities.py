# Chapter 2: Foundations of PydanticAI
# Section: Custom Capabilities
# Language: python  |  source.md line 519
from pydantic_ai import Agent, RunContext
from pydantic_ai.capabilities import Capability

refunds = Capability(
    id='refunds',
    description='Handle refund eligibility and status checks.',
    instructions='Always confirm the order ID before issuing a refund.',
)

@refunds.tool
def check_refund_status(ctx: RunContext[None], order_id: str) -> str:
    """Check the refund status for an order."""
    return f'Order {order_id}: eligible for refund within 30 days.'

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[refunds],
)
result = agent.run_sync('Can I get a refund for order #12345?')
print(result.output)
