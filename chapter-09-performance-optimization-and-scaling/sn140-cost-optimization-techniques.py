# Chapter 9: Performance Optimization and Scaling
# Section: Cost Optimization Techniques
# Language: python  |  source.md line 3442
from pydantic_ai import Agent
from pydantic_ai.settings import ModelSettings

agent = Agent(
    'openai:gpt-5.6-terra',
    model_settings=ModelSettings(max_tokens=250),
)
