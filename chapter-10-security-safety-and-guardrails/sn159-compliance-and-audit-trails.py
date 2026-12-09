# Chapter 10: Security, Safety and Guardrails
# Section: Compliance and Audit Trails
# Language: python  |  source.md line 3871
import asyncio
from dataclasses import dataclass, field

from pydantic_ai import Agent, RunContext

_cache: dict[str, object] = {}

@dataclass
class UserDeps:
    user_id: str

    async def delete_user(self, user_id: str) -> None:
        # Delete the user's records from your database here
        ...

agent = Agent('openai:gpt-5.6-terra', deps_type=UserDeps)

async def delete_user_data(deps: UserDeps, user_id: str):
    # Delete from database
    await deps.delete_user(user_id)
    # Invalidate any caches
    removed = {k: v for k, v in _cache.items() if user_id not in k}
    for k in removed:
        _cache.pop(k, None)

asyncio.run(delete_user_data(UserDeps(user_id='u-123'), 'u-123'))
