# Chapter 9: Performance Optimization and Scaling
# Section: Caching Strategies for LLM Calls
# Language: python  |  source.md line 3183
from functools import lru_cache
import hashlib

_cache: dict[str, object] = {}

async def cached_agent_run(agent, prompt: str, deps):
    cache_key = hashlib.sha256(
        f'{prompt}:{id(deps)}'.encode()
    ).hexdigest()
    
    if cache_key in _cache:
        return _cache[cache_key]
    
    result = await agent.run(prompt, deps=deps)
    _cache[cache_key] = result.output
    return result.output
