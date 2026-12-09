# Chapter 5: Tool Calling and Agent Capabilities
# Section: Error Handling in Tool Execution
# Language: python  |  source.md line 1676
from pydantic_ai import Agent, RunContext, ModelRetry

def validate_amount(ctx: RunContext[object], amount: int) -> None:
    """Validate that the amount does not exceed the limit."""
    if amount > 10000:
        raise ModelRetry('Amount exceeds maximum allowed')

@agent.tool(args_validator=validate_amount)
def sensitive_operation(ctx: RunContext[object], amount: int) -> str:
    """Perform a sensitive operation."""
    return 'done'
