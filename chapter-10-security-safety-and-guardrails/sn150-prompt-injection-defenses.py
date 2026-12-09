# Chapter 10: Security, Safety and Guardrails
# Section: Prompt Injection Defenses
# Language: python  |  source.md line 3658
from pydantic_ai import Agent
from pydantic_ai_shields import InputGuard

agent = Agent(
    'openai:gpt-5.6-terra',
    capabilities=[
        InputGuard(guard=lambda prompt: 'jailbreak' not in prompt.lower()),
    ],
)
