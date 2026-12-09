# Chapter 2: Foundations of PydanticAI
# Section: Configuration and Environment Variables
# Language: python  |  source.md line 376
from pydantic_ai import Agent
from pydantic_ai.models import override_allow_model_requests
from pydantic_ai.models.test import TestModel

agent = Agent('openai:gpt-5.6-terra')

# This will fail while model requests are disabled:
with override_allow_model_requests(False):
    try:
        agent.run_sync('Hello')
    except Exception as e:
        print(e)  # Model requests are disabled

# But this works with a test model override:
with agent.override(model=TestModel()):
    result = agent.run_sync('Hello')
