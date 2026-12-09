# Chapter 2: Foundations of PydanticAI
# Section: Understanding the Pydantic Connection
# Language: python  |  source.md line 401
from pydantic import BaseModel
from pydantic_ai import Agent

class WeatherReport(BaseModel):
    location: str
    temperature_celsius: float
    conditions: str
    humidity_percent: int

agent = Agent('openai:gpt-5.6-terra', output_type=WeatherReport)
result = agent.run_sync('What is the weather in London?')
report: WeatherReport = result.output
print(report.temperature_celsius)  # Type-safe access with IDE autocomplete
