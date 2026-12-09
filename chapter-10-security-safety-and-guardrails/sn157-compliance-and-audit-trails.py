# Chapter 10: Security, Safety and Guardrails
# Section: Compliance and Audit Trails
# Language: python  |  source.md line 3819
import logfire
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

logfire.configure()  # requires a configured Logfire project; add send_to_logfire=False to trace locally

@dataclass
class UserDeps:
    user_id: str
    db: DatabaseConn

agent = Agent('openai:gpt-5.6-terra', deps_type=UserDeps)

@agent.system_prompt
def audit_system_prompt(ctx: RunContext[UserDeps]) -> str:
    return f'User ID: {ctx.deps.user_id}. All interactions are logged.'
