# Chapter 10: Security, Safety and Guardrails
# Section: Compliance and Audit Trails
# Language: python  |  source.md line 3841
import asyncio
from dataclasses import dataclass

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

@dataclass
class UserDeps:
    user_id: str

user_deps = UserDeps(user_id='u-123')
session_id = 's-456'

async def main():
    result = await agent.run(
        'Query',
        deps=user_deps,
        metadata={'user_id': user_deps.user_id, 'session_id': session_id},
    )
    print(result.output)

asyncio.run(main())
