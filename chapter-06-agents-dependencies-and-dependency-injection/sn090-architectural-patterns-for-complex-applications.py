# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Architectural Patterns for Complex Applications
# Language: python  |  source.md line 2148
from dataclasses import dataclass
from pydantic_ai import Agent

@dataclass
class SupportDeps:
    db: DatabaseConn
    config: AppConfig

agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a customer support agent.',
    deps_type=SupportDeps,
)
