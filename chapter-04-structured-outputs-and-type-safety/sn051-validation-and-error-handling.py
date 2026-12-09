# Chapter 4: Structured Outputs and Type Safety
# Section: Validation and Error Handling
# Language: python  |  source.md line 1172
from pydantic_ai import Agent, AgentRetries

agent = Agent(
    'openai:gpt-5.6-terra',
    output_type=Person,
    retries=AgentRetries(output=3, tools=2),
)
