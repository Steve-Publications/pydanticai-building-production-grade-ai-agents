# Chapter 4: Structured Outputs and Type Safety
# Section: Validation and Error Handling
# Language: python  |  source.md line 1163
from pydantic_ai import Agent

# Default: 1 retry for output validation
agent = Agent('openai:gpt-5.6-terra', output_type=Person, retries=3)
