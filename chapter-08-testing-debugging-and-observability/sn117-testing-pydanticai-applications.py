# Chapter 8: Testing, Debugging and Observability
# Section: Testing PydanticAI Applications
# Language: python  |  source.md line 2935
import pytest
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel
from pydantic_ai.models.function import FunctionModel

@pytest.fixture
def test_agent():
    agent = Agent('openai:gpt-5.6-terra', output_type=WeatherReport)
    m = TestModel()
    with agent.override(model=m):
        yield agent

async def test_weather(test_agent):
    result = await test_agent.run('Weather in Paris?')
    assert isinstance(result.output, WeatherReport)
