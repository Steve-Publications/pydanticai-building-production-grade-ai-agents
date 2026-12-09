# Chapter 10: Security, Safety and Guardrails
# Section: Access Control and Authentication
# Language: python  |  source.md line 3785
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

@dataclass
class DatabaseConn:
    conn_string: str

    def query(self, sql: str, params: tuple) -> dict:
        # In production, this would run a parameterized query against a real database
        return {'rows': []}

@dataclass
class UserDeps:
    user_id: str
    db: DatabaseConn

agent = Agent('openai:gpt-5.6-terra', deps_type=UserDeps)

@agent.tool
def get_user_data(ctx: RunContext[UserDeps]) -> dict:
    """Get data for the current user only."""
    # Parameterized query: never interpolate values into SQL text,
    # even when they come from trusted dependencies
    return ctx.deps.db.query('SELECT * FROM data WHERE user_id = $1', (ctx.deps.user_id,))
