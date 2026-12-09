# Chapter 4: Structured Outputs and Type Safety
# Section: NativeOutput: Leveraging Provider-Side Structured Outputs
# Language: python  |  source.md line 1348
from pydantic import BaseModel
from pydantic_ai import Agent, NativeOutput

class WeatherReport(BaseModel):
    location: str
    temperature_celsius: float
    conditions: str

agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=NativeOutput(WeatherReport),
)
result = agent.run_sync('What is the weather in London?')
report: WeatherReport = result.output
print(report.temperature_celsius)
