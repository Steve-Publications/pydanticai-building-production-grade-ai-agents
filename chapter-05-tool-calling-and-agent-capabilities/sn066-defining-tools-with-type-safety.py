# Chapter 5: Tool Calling and Agent Capabilities
# Section: Defining Tools with Type Safety
# Language: python  |  source.md line 1559
from pydantic_ai import Agent, RunContext
from dataclasses import dataclass

@dataclass
class DatabaseConn:
    api_key: str

agent = Agent('openai:gpt-5.6-terra', deps_type=DatabaseConn)

@agent.tool
def get_user_balance(ctx: RunContext[DatabaseConn], user_id: int) -> float:
    """Retrieve the current balance for a given user ID.
    
    Args:
        user_id: The unique identifier of the user
    """
    # In production, this would query a real database
    return 1234.56
