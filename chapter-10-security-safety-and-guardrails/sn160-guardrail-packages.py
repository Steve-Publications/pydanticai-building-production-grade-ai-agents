# Chapter 10: Security, Safety and Guardrails
# Section: Guardrail Packages
# Language: python  |  source.md line 3912
from pydantic_ai import Agent
from pydantic_ai_shields import (
    InputGuard, OutputGuard, CostTracking
)

def safe_input(prompt: str) -> bool:
    return 'jailbreak' not in prompt.lower()

def safe_output(output: str) -> bool:
    return 'SSN' not in output

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[
        InputGuard(guard=lambda p: safe_input(p)),
        OutputGuard(guard=lambda o: safe_output(o)),
        CostTracking(budget_usd=1.0),
    ],
)
