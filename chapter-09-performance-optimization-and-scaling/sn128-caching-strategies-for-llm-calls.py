# Chapter 9: Performance Optimization and Scaling
# Section: Caching Strategies for LLM Calls
# Language: python  |  source.md line 3204
from pydantic_ai import Agent
from pydantic_ai.capabilities import Caching

agent = Agent(
    'anthropic:claude-sonnet-5',
    instructions='...',
    capabilities=[Caching()],  # cache instructions, tools and history prefix
)
