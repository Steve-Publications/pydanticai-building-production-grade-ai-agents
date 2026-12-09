# Chapter 2: Foundations of PydanticAI
# Section: Built-in Capabilities
# Language: python  |  source.md line 462
from pydantic_ai import Agent
from pydantic_ai.capabilities import ImageGeneration

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[ImageGeneration()],
)
result = agent.run_sync('Generate an image of a sunset over mountains.')
# The agent uses the model's native image generation capability
