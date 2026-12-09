# Chapter 7: Workflows and Multi-Agent Systems
# Section: Step-by-Step Walkthrough: Durable Agent with DBOS
# Language: python  |  source.md line 2800
from pydantic_ai import Agent
from pydantic_ai.durable_exec.dbos import DBOSDurability

durable_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a research assistant.',
    deps_type=ResearchDeps,
    name='research-agent',
    model_settings={'max_retries': 0},  # Let DBOS handle model request retries instead
    capabilities=[
        DBOSDurability(
            model_step_config={'retries_allowed': True, 'max_attempts': 3},
            mcp_step_config={'retries_allowed': True, 'max_attempts': 2},
        ),
    ],
)
