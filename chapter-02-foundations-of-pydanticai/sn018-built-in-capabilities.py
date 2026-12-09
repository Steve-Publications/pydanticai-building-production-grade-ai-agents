# Chapter 2: Foundations of PydanticAI
# Section: Built-in Capabilities
# Language: python  |  source.md line 433
from pydantic_ai import Agent
from pydantic_ai.capabilities import Thinking

agent = Agent(
    'anthropic:claude-sonnet-5',
    instructions='Solve complex problems step by step.',
    capabilities=[Thinking()],  # Enable reasoning
)
result = agent.run_sync('What is the sum of all prime numbers less than 100?')
print(result.output)
