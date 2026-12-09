# Chapter 5: Tool Calling and Agent Capabilities
# Section: Tool Return Schemas
# Language: python  |  source.md line 1907
from pydantic_ai import Agent
from pydantic_ai.capabilities import IncludeToolReturnSchemas

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[IncludeToolReturnSchemas()],
)
