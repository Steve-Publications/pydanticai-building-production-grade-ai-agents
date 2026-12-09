# Chapter 9: Performance Optimization and Scaling
# Section: Rate Limiting and Retry Logic
# Language: python  |  source.md line 3371
import httpx2
from httpx2 import AsyncClient
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.retries import AsyncHTTPX2TenacityTransport, RetryConfig
from tenacity import retry_if_exception_type, stop_after_attempt, wait_exponential

retrying_model = OpenAIChatModel(
    'gpt-5.6-terra',
    provider=OpenAIProvider(
        http_client=AsyncClient(
            transport=AsyncHTTPX2TenacityTransport(
                config=RetryConfig(
                    stop=stop_after_attempt(3),
                    wait=wait_exponential(multiplier=1, min=1, max=10),
                    retry=retry_if_exception_type((httpx2.HTTPStatusError, httpx2.ConnectError)),
                ),
            ),
        ),
    ),
)
