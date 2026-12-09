# Chapter 5: Tool Calling and Agent Capabilities
# Section: Error Handling in Tool Execution
# Language: python  |  source.md line 1694
import httpx

@agent.tool
def fetch_data(ctx: RunContext[DatabaseConn], url: str) -> dict:
    """Fetch data from a URL."""
    try:
        response = httpx.get(url, timeout=10.0)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPError as e:
        raise RuntimeError(f'Failed to fetch {url}: {e}')
