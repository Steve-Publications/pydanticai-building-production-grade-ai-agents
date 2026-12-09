# Chapter 2: Foundations of PydanticAI
# Section: Fallback Models for Resilience
# Language: python  |  source.md line 630
from pydantic_ai import Agent
from pydantic_ai.capabilities import ModelFallback

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[ModelFallback('anthropic:claude-sonnet-5')],
)
