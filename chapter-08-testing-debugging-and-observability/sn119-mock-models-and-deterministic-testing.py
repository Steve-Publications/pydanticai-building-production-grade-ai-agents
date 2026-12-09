# Chapter 8: Testing, Debugging and Observability
# Section: Mock Models and Deterministic Testing
# Language: python  |  source.md line 2973
import pytest

from pydantic_ai import Agent, capture_run_messages
from pydantic_ai.models.test import TestModel

agent = Agent('openai:gpt-5.6-terra')

@agent.tool_plain
def get_balance(user_id: int) -> float:
    """Get the balance for a user."""
    return 1234.56

async def test_tool_call():
    with agent.override(model=TestModel()), capture_run_messages() as messages:
        result = await agent.run('Check balance for user 123')

    # Verify the tool was called correctly
    tool_calls = [msg for msg in messages if hasattr(msg, 'tool_calls')]
    assert len(tool_calls) > 0
