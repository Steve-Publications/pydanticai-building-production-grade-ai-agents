# Chapter 3: Models, Prompts and Messages
# Section: Temperature, Top-P and Other Hyperparameters
# Language: python  |  source.md line 911
from pydantic_ai import Agent
from pydantic_ai.settings import ModelSettings

agent = Agent(
    'openai:gpt-5.6-terra',
    model_settings=ModelSettings(temperature=0.3, max_tokens=500),
)
