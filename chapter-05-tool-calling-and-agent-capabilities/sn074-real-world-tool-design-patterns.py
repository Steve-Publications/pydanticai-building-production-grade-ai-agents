# Chapter 5: Tool Calling and Agent Capabilities
# Section: Real-World Tool Design Patterns
# Language: python  |  source.md line 1724
from dataclasses import dataclass
import httpx

from pydantic_ai import Agent, RunContext

@dataclass
class DatabaseConn:
    api_key: str

    def get_customer(self, customer_id: str) -> dict:
        # In production, this would query a real database
        return {'id': customer_id, 'name': 'Ada Lovelace'}

@dataclass
class AppConfig:
    api_url: str
    user_role: str

@dataclass
class AppDeps:
    db: DatabaseConn
    http_client: httpx.Client  # sync client: the tools below call it synchronously
    config: AppConfig

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)

@agent.tool
def get_customer(ctx: RunContext[AppDeps], customer_id: str) -> dict:
    """Get customer details by ID."""
    return ctx.deps.db.get_customer(customer_id)

@agent.tool
def send_notification(ctx: RunContext[AppDeps], customer_id: str, message: str) -> None:
    """Send a notification to a customer."""
    customer = ctx.deps.db.get_customer(customer_id)
    ctx.deps.http_client.post(
        f'{ctx.deps.config.api_url}/notify',
        json={'customer': customer, 'message': message},
    )
