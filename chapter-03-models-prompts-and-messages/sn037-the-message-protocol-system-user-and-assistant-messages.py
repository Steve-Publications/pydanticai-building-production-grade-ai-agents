# Chapter 3: Models, Prompts and Messages
# Section: The Message Protocol: System, User and Assistant Messages
# Language: python  |  source.md line 834
from pydantic_ai import Agent
from pydantic_ai.capabilities import ReinjectSystemPrompt

agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a helpful assistant.',
    capabilities=[ReinjectSystemPrompt()],
)

# Simulate an externally stored conversation (no system prompt in it)
previous = agent.run_sync('My name is Sam.')
external_messages = previous.all_messages()

# Even with external history lacking system prompts, instructions are applied
result = agent.run_sync('What is my name?', message_history=external_messages)
print(result.output)
