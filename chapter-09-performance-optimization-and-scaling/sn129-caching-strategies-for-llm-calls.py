# Chapter 9: Performance Optimization and Scaling
# Section: Caching Strategies for LLM Calls
# Language: python  |  source.md line 3219
import hashlib
import time
from typing import Optional

_cache: dict[str, tuple[float, object]] = {}

async def cached_run(agent, prompt: str, deps, ttl: int = 3600):
    cache_key = hashlib.sha256(
        f'{prompt}:{id(deps)}'.encode()
    ).hexdigest()
    
    if cache_key in _cache:
        timestamp, result = _cache[cache_key]
        if time.time() - timestamp < ttl:
            return result
    
    full_result = await agent.run(prompt, deps=deps)
    _cache[cache_key] = (time.time(), full_result.output)
    return full_result.output
