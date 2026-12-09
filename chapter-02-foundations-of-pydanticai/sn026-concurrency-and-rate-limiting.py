# Chapter 2: Foundations of PydanticAI
# Section: Concurrency and Rate Limiting
# Language: python  |  source.md line 595
from pydantic_ai import Agent, ConcurrencyLimit
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.models.concurrency import ConcurrencyLimitedModel

model = ConcurrencyLimitedModel(
    OpenAIChatModel('gpt-5.6-terra'),
    limiter=ConcurrencyLimit(max_running=5, max_queued=20),
)
agent = Agent(model)
