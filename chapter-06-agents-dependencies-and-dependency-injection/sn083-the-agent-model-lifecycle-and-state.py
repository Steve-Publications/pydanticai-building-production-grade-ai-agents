# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: The Agent Model: Lifecycle and State
# Language: python  |  source.md line 1955
# agent.py
from dataclasses import dataclass

from pydantic_ai import Agent

@dataclass
class WeatherService:
    api_key: str

weather_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a weather assistant.',
    deps_type=WeatherService,
)
