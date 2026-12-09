# Chapter 8: Testing, Debugging and Observability
# Section: Testing PydanticAI Applications
# Language: python  |  source.md line 2885
from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel

class WeatherReport(BaseModel):
    location: str
    temperature_celsius: float

agent = Agent('openai:gpt-5.6-terra', output_type=WeatherReport)

async def test_weather_extraction():
    m = TestModel()
    with agent.override(model=m):
        result = await agent.run('What is the weather in London?')
        assert isinstance(result.output, WeatherReport)
        # TestModel fills values procedurally (e.g. location='a'), so tests
        # should assert on types and structure, not contextual content.
