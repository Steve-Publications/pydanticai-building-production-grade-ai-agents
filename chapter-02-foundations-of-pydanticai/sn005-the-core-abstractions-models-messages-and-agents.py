# Chapter 2: Foundations of PydanticAI
# Section: The Core Abstractions: Models, Messages and Agents
# Language: python  |  source.md line 161
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel

# Using the default provider (reads OPENAI_API_KEY from environment)
model = OpenAIChatModel('gpt-5.6-terra')
agent = Agent(model)

# Or with a custom API key
import os
os.environ['OPENAI_API_KEY'] = 'your-key-here'
model_with_key = OpenAIChatModel('gpt-5.6-terra')
agent2 = Agent(model_with_key)
