# Chapter 2: Foundations of PydanticAI
# Section: Configuration and Environment Variables
# Language: python  |  source.md line 344
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel

agent = Agent('openai:gpt-5.6-terra', defer_model_check=True)
with agent.override(model=TestModel()):
    result = agent.run_sync('Hello')
    # Uses the test model instead of OpenAI, no API call made
