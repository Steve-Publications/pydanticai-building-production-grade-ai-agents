# Chapter 5: Tool Calling and Agent Capabilities
# Section: Real-World Tool Design Patterns
# Language: python  |  source.md line 1768
from pydantic_ai import RunContext
from pydantic_ai.tools import ToolDefinition

def only_for_admins(ctx: RunContext[AppDeps], tool_def: ToolDefinition) -> ToolDefinition | None:
    if ctx.deps.config.user_role == 'admin':
        return tool_def
    return None

@agent.tool(prepare=only_for_admins)
def delete_user(ctx: RunContext[AppDeps], user_id: str) -> str:
    """Delete a user account."""
    return 'deleted'
