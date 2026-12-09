# Chapter 10: Security, Safety and Guardrails
# Section: Access Control and Authentication
# Language: python  |  source.md line 3754
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext
from pydantic_ai.tools import ToolDefinition

@dataclass
class UserContext:
    user_id: str
    role: str  # 'admin', 'user', 'readonly'

def tool_permissions(ctx: RunContext[UserContext], tool_def: ToolDefinition) -> ToolDefinition | None:
    if tool_def.name in ('delete_user', 'modify_config') and ctx.deps.role != 'admin':
        return None  # Hide the tool
    return tool_def

agent = Agent(
    'openai:gpt-5.6-terra',
    deps_type=UserContext,
)

@agent.tool(prepare=tool_permissions)
def delete_user(ctx: RunContext[UserContext], user_id: str) -> str:
    """Delete a user account."""
    return 'deleted'
