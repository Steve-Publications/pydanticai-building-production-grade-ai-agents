# Chapter 5: Tool Calling and Agent Capabilities
# Section: Real-World Tool Design Patterns
# Language: python  |  source.md line 1785
@agent.tool(sequential=True)
def deploy_application(ctx: RunContext[AppDeps], version: str) -> str:
    """Deploy the application to production."""
    # This should not overlap with other tool calls
    return f'Deployed {version}'
