# Chapter 2: Foundations of PydanticAI
# Section: Configuration and Environment Variables
# Language: python  |  source.md line 328
import os
from pydantic_ai import Agent

os.environ.pop('OPENAI_API_KEY', None)  # Remove for demonstration

agent = Agent('openai:gpt-5.6-terra', defer_model_check=True)
# No error yet; model is checked lazily
try:
    result = agent.run_sync('Hello')
except Exception as e:
    print(e)  # Missing API key error
