# Chapter 10: Security, Safety and Guardrails
# Section: Input Validation and Sanitization
# Language: python  |  source.md line 3618
from pydantic_ai import Agent
from pydantic_ai.settings import ModelSettings

agent = Agent(
    'openai:gpt-5.6-terra',
    model_settings=ModelSettings(max_tokens=4096),
)
