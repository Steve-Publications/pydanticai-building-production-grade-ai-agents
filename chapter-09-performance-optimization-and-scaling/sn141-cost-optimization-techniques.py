# Chapter 9: Performance Optimization and Scaling
# Section: Cost Optimization Techniques
# Language: python  |  source.md line 3456
import asyncio

from pydantic_ai import Agent
from pydantic_ai.usage import UsageLimits

agent = Agent('openai:gpt-5.6-terra')

async def main():
    result = await agent.run(
        'Analyze this document',
        usage_limits=UsageLimits(
            total_tokens_limit=5000,
            request_limit=3,
            cost_limit=0.50,  # dollar ceiling, priced via the bundled genai-prices data
        ),
    )

asyncio.run(main())
