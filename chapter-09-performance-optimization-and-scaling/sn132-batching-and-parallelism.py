# Chapter 9: Performance Optimization and Scaling
# Section: Batching and Parallelism
# Language: python  |  source.md line 3300
from pydantic_ai import Agent, RunContext

def fetch_weather(city: str) -> dict:
    # In production, this would call a weather API
    return {'city': city, 'temp_c': 15}

def fetch_air_quality(city: str) -> dict:
    # In production, this would call an air-quality API
    return {'city': city, 'aqi': 42}

agent = Agent('openai:gpt-5.6-terra')

@agent.tool
def get_weather(ctx: RunContext[object], city: str) -> dict:
    """Get weather for a city."""
    return fetch_weather(city)

@agent.tool
def get_air_quality(ctx: RunContext[object], city: str) -> dict:
    """Get air quality for a city."""
    return fetch_air_quality(city)
