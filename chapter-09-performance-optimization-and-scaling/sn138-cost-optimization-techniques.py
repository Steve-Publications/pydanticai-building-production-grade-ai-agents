# Chapter 9: Performance Optimization and Scaling
# Section: Cost Optimization Techniques
# Language: python  |  source.md line 3414
from pydantic_ai import Agent

# Simple fact retrieval: use a cheap model
simple_agent = Agent('openai:gpt-5.6-luna', instructions='Answer briefly.')

# Complex reasoning: use an expensive model
complex_agent = Agent('anthropic:claude-sonnet-5', instructions='Think carefully.')
