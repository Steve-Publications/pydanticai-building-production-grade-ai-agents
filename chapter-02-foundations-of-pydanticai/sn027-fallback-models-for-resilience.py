# Chapter 2: Foundations of PydanticAI
# Section: Fallback Models for Resilience
# Language: python  |  source.md line 613
from pydantic_ai import Agent
from pydantic_ai.models.fallback import FallbackModel
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.models.anthropic import AnthropicModel

model = FallbackModel(
    OpenAIChatModel('gpt-5.6-terra'),
    AnthropicModel('claude-sonnet-5'),
)
agent = Agent(model)
