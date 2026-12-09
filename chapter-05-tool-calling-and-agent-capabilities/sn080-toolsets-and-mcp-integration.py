# Chapter 5: Tool Calling and Agent Capabilities
# Section: Toolsets and MCP Integration
# Language: python  |  source.md line 1854
from pydantic_ai import Agent, RunContext
from pydantic_ai.toolsets import FunctionToolset

def get_weather(ctx: RunContext[str], city: str) -> str:
    """Get the current weather for a city."""
    return f'Sunny in {city}'

def get_forecast(ctx: RunContext[str], city: str) -> str:
    """Get the weather forecast for a city."""
    return f'Rain expected tomorrow in {city}'

class WeatherToolset(FunctionToolset[str]):
    def __init__(self) -> None:
        super().__init__([get_weather, get_forecast])

agent = Agent('openai:gpt-5.6-terra', deps_type=str)

@agent.toolset
async def weather_toolset(ctx: RunContext[str]) -> WeatherToolset:
    return WeatherToolset()
