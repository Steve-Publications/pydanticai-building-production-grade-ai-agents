# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Custom Dependency Providers
# Language: python  |  source.md line 2071
from dataclasses import dataclass
import httpx

@dataclass
class APIClient:
    base_url: str
    _client: httpx.AsyncClient | None = None

    async def client(self) -> httpx.AsyncClient:
        if self._client is None:
            self._client = httpx.AsyncClient(
                base_url=self.base_url,
                timeout=30.0,
            )
        return self._client

    async def close(self):
        if self._client:
            await self._client.aclose()

@dataclass
class AppDeps:
    api: APIClient
    db: DatabaseConn

# Create once at startup
deps = AppDeps(
    api=APIClient(base_url='https://api.example.com'),
    db=DatabaseConn(connection_string='postgresql://...', api_key='secret'),
)

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)
