# Chapter 9: Performance Optimization and Scaling
# Section: Rate Limiting and Retry Logic
# Language: python  |  source.md line 3356
import httpx2
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

model = OpenAIChatModel(
    'gpt-5.6-terra',
    provider=OpenAIProvider(
        http_client=httpx2.AsyncClient(),
    ),
)
