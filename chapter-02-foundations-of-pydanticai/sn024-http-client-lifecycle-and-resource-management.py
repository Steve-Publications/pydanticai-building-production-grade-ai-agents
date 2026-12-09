# Chapter 2: Foundations of PydanticAI
# Section: HTTP Client Lifecycle and Resource Management
# Language: python  |  source.md line 548
import asyncio
from httpx2 import AsyncClient

from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

client = AsyncClient()
model = OpenAIChatModel(
    'gpt-5.6-terra',
    provider=OpenAIProvider(http_client=client),
)

async def main():
    # Wrap in async context to ensure cleanup
    async with model:
        agent = Agent(model)
        result = await agent.run('Hello')
        print(result.output)

    # If you do not use the context manager, close manually:
    await client.aclose()

asyncio.run(main())
