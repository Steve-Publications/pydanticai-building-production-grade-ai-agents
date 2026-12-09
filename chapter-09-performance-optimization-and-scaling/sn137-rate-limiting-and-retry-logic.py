# Chapter 9: Performance Optimization and Scaling
# Section: Rate Limiting and Retry Logic
# Language: python  |  source.md line 3397
from pydantic_ai import ConcurrencyLimit
from pydantic_ai.models.concurrency import ConcurrencyLimitedModel
from pydantic_ai.models.openai import OpenAIChatModel

limited_model = ConcurrencyLimitedModel(
    OpenAIChatModel('gpt-5.6-terra'),
    limiter=ConcurrencyLimit(max_running=5, max_queued=20),
)
