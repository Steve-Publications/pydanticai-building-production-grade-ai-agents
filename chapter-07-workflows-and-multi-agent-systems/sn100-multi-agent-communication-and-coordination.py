# Chapter 7: Workflows and Multi-Agent Systems
# Section: Multi-Agent Communication and Coordination
# Language: python  |  source.md line 2383
from dataclasses import dataclass
from pydantic_ai import Agent, RunContext

@dataclass
class BillingDeps:
    api_key: str

@dataclass
class SupportDeps:
    billing: BillingDeps

support_agent = Agent('openai:gpt-5.6-terra', deps_type=SupportDeps)
billing_agent = Agent('anthropic:claude-sonnet-5', deps_type=BillingDeps)

@support_agent.tool
async def check_billing_status(ctx: RunContext[SupportDeps], customer_id: str) -> str:
    """Check the billing status for a customer."""
    result = await billing_agent.run(
        f'Check billing for customer {customer_id}',
        deps=ctx.deps.billing,
        usage=ctx.usage,
    )
    return result.output
