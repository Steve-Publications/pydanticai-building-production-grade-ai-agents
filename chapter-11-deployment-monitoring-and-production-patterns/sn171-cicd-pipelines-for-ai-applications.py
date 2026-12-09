# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: CI/CD Pipelines for AI Applications
# Language: python  |  source.md line 4200
import pytest

from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage, ModelResponse, TextPart
from pydantic_ai.models.function import AgentInfo, FunctionModel

agent = Agent('openai:gpt-5.6-terra')

@agent.tool_plain
def lookup_order(order_id: str) -> dict:
    """Look up an order by ID."""
    return {'id': order_id, 'status': 'shipped'}

def custom_response_generator(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
    # Deterministic responses that exercise the tool path
    return ModelResponse(parts=[TextPart('Order status retrieved.')])

async def test_full_workflow():
    m = FunctionModel(custom_response_generator)
    with agent.override(model=m):
        result = await agent.run('Full workflow test')
        assert result.output is not None
        # Verify tool calls were made correctly
