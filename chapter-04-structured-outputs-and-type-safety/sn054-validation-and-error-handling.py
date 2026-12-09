# Chapter 4: Structured Outputs and Type Safety
# Section: Validation and Error Handling
# Language: python  |  source.md line 1224
from pydantic_ai import Agent

agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=Person,
    validation_context={'environment': 'production'},
)
