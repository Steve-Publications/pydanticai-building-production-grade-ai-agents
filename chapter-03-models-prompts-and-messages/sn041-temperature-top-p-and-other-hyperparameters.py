# Chapter 3: Models, Prompts and Messages
# Section: Temperature, Top-P and Other Hyperparameters
# Language: python  |  source.md line 923
from pydantic_ai import Agent, RunContext
from pydantic_ai.settings import ModelSettings

agent = Agent(
    'openai:gpt-5.6-terra',
    model_settings=lambda ctx: ModelSettings(
        temperature=0.1 if ctx.usage.input_tokens > 1000 else 0.7,
    ),
)
