# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Dependency Injection Fundamentals
# Language: python  |  source.md line 2005
from dataclasses import dataclass
from pydantic_ai import Agent, ModelRetry, RunContext

@dataclass
class DatabaseConn:
    connection_string: str
    api_key: str

    def query_order(self, order_id: str) -> dict:
        # In production, this would query a real database
        return {'id': order_id, 'status': 'shipped'}

@dataclass
class AppConfig:
    company_name: str
    support_email: str
    user_language: str = 'en'
    max_response_length: int = 500

@dataclass
class AppDeps:
    db: DatabaseConn
    config: AppConfig

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)

@agent.instructions
def get_instructions(ctx: RunContext[AppDeps]) -> str:
    return (
        f'You are a support agent for {ctx.deps.config.company_name}.\n'
        f'Respond to customers at {ctx.deps.config.support_email}\n'
    )

@agent.tool
def lookup_order(ctx: RunContext[AppDeps], order_id: str) -> dict:
    """Look up an order by its ID."""
    return ctx.deps.db.query_order(order_id)

@agent.output_validator
def validate_response(ctx: RunContext[AppDeps], response: str) -> str:
    if len(response) > ctx.deps.config.max_response_length:
        raise ModelRetry(f'Response too long (max {ctx.deps.config.max_response_length})')
    return response
