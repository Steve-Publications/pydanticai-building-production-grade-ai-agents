# Chapter 5: Tool Calling and Agent Capabilities
# Section: Real-World Tool Design Patterns
# Language: python  |  source.md line 1795
from pydantic_ai import Agent, DeferredToolRequests

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps, output_type=[str, DeferredToolRequests])

@agent.tool(requires_approval=True)
def transfer_funds(ctx: RunContext[AppDeps], amount: float, to_account: str) -> str:
    """Transfer funds to another account."""
    return f'Transferred {amount} to {to_account}'
