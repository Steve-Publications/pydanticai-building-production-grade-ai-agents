# Chapter 5: Tool Calling and Agent Capabilities
# Section: Error Handling in Tool Execution
# Language: python  |  source.md line 1710
@agent.tool(timeout=30.0)
def slow_operation(ctx: RunContext[object], query: str) -> str:
    """A potentially slow operation."""
    # If this takes longer than 30 seconds, the tool is considered failed
    return f'Processed {query}'
