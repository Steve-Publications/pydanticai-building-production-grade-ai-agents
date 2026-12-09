# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Template Strings for Agent Specs
# Language: python  |  source.md line 2271
from dataclasses import dataclass

from pydantic_ai import Agent

@dataclass
class UserContext:
    user_name: str
    task_type: str

agent = Agent.from_file('agent.yaml', deps_type=UserContext)
result = agent.run_sync('Find recent papers on AI safety', deps=UserContext(user_name='Alice', task_type='alignment'))
