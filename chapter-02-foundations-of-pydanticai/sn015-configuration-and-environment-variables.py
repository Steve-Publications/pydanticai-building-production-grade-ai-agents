# Chapter 2: Foundations of PydanticAI
# Section: Configuration and Environment Variables
# Language: python  |  source.md line 356
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel

class AppDeps:
    def __init__(self, user_id: str):
        self.user_id = user_id

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)

with agent.override(
    model=TestModel(),
    deps=AppDeps(user_id='test-123'),
):
    result = agent.run_sync('What is my user ID?')
    # Runs with test model and test dependencies, fully deterministic
