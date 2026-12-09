# Chapter 7: Workflows and Multi-Agent Systems
# Section: Step-by-Step Walkthrough: Durable Agent with DBOS
# Language: python  |  source.md line 2697
from pydantic_ai import Agent
from pydantic_ai.durable_exec.dbos import DBOSDurability
from dataclasses import dataclass

@dataclass
class ResearchDeps:
    api_key: str
    max_iterations: int = 3

# Create a regular agent with a unique name (required for durable execution)
durable_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a research assistant.',
    deps_type=ResearchDeps,
    name='research-agent',  # Must be unique and stable
    capabilities=[DBOSDurability()],
)
