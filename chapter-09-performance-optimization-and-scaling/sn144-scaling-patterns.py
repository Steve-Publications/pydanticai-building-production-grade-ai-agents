# Chapter 9: Performance Optimization and Scaling
# Section: Scaling Patterns
# Language: python  |  source.md line 3524
import asyncio
from dataclasses import dataclass

import asyncpg
import httpx2

@dataclass
class AppDeps:
    db_pool: asyncpg.Pool
    http_client: httpx2.AsyncClient

async def create_deps() -> AppDeps:
    # Create once at startup
    return AppDeps(
        db_pool=await asyncpg.create_pool('postgresql://...'),
        http_client=httpx2.AsyncClient(),
    )
