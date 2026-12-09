# Chapter 2: Foundations of PydanticAI
# Section: Adding Structure: Instructions and System Prompts
# Language: python  |  source.md line 274
from pydantic_ai import Agent

agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a helpful travel assistant who gives concise, practical advice.',
)
result = agent.run_sync('Plan a three-day trip to Tokyo.')
print(result.output)
