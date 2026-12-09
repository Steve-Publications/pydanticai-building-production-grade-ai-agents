# Chapter 3: Models, Prompts and Messages
# Section: Usage Limits and Cost Control
# Language: python  |  source.md line 1043
import asyncio

from pydantic_ai import Agent, UsageLimits

agent = Agent('openai:gpt-5.6-terra')

async def main():
    result = await agent.run(
        'Analyze this document.',
        usage_limits=UsageLimits(
            request_limit=5,
            total_tokens_limit=10000,
        ),
    )
    print(result.output)

asyncio.run(main())
