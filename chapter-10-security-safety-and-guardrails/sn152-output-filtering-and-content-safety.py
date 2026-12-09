# Chapter 10: Security, Safety and Guardrails
# Section: Output Filtering and Content Safety
# Language: python  |  source.md line 3694
from pydantic_ai import Agent
from pydantic_ai_shields import OutputGuard

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[
        OutputGuard(guard=lambda output: 'SSN' not in output),
    ],
)
