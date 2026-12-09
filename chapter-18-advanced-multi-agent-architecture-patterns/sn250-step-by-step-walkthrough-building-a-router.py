# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: Step-by-Step Walkthrough: Building a Router
# Language: python  |  source.md line 7131
from dataclasses import dataclass, field

@dataclass
class RouterDeps:
    """Shared dependencies for all specialists (user/session context)."""
    user_id: str
    account_cache: dict = field(default_factory=dict)

billing_agent = Agent(
    'anthropic:claude-sonnet-5',
    deps_type=RouterDeps,
    instructions='You are the billing specialist. Handle all payment and invoice questions.',
)

technical_agent = Agent(
    'openai:gpt-5.6-terra',
    deps_type=RouterDeps,
    instructions='You are the technical specialist. Help with product issues and setup.',
)

sales_agent = Agent(
    'openai:gpt-5.6-terra',
    deps_type=RouterDeps,
    instructions='You are the sales specialist. Help with new features and upgrades.',
)

general_agent = Agent(
    'openai:gpt-5.6-luna',
    instructions='You are the general support agent. Handle routine questions.',
)
