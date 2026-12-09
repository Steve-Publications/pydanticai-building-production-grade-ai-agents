# Chapter 7: Workflows and Multi-Agent Systems
# Section: Step-by-Step Walkthrough: Durable Agent with DBOS
# Language: python  |  source.md line 2723
from dbos import DBOS
from pydantic_ai import RunContext

@durable_agent.tool
@DBOS.step()  # Mark this tool as a checkpointed step
async def fetch_web_data(ctx: RunContext[ResearchDeps], url: str) -> str:
    """Fetch data from a URL."""
    import httpx
    async with httpx.AsyncClient() as client:
        response = await client.get(url, timeout=30.0)
        response.raise_for_status()
        return response.text[:4000]  # Truncate to avoid token limits
