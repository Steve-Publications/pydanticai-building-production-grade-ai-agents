# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Alerting and Incident Response
# Language: python  |  source.md line 4126
import asyncio
import time

import logfire

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')
prompt = 'Summarize this document'

async def main():
    start = time.time()
    result = await agent.run(prompt)
    duration = time.time() - start

    if duration > 10.0:
        logfire.warning('Slow agent run', duration=duration)

asyncio.run(main())
