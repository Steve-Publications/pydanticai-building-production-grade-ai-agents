# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: The Agent Model: Lifecycle and State
# Language: python  |  source.md line 1972
# main.py
from agent import weather_agent, WeatherService

async def handle_request(user_input: str):
    deps = WeatherService(api_key='key')
    result = await weather_agent.run(user_input, deps=deps)
    return result.output
