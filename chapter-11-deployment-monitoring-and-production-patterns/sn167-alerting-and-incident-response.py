# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Alerting and Incident Response
# Language: python  |  source.md line 4097
import asyncio
import time

import logfire

from pydantic_ai import Agent
from pydantic_ai.exceptions import UnexpectedModelBehavior

agent = Agent('openai:gpt-5.6-terra')

def send_alert(message: str) -> None:
    ...  # call your alerting system here

async def main():
    prompt = 'Extract the order details'
    try:
        result = await agent.run(prompt)
    except UnexpectedModelBehavior:
        # Raised when output validation exhausted its retry budget
        logfire.warning('Validation failed after retries', prompt_length=len(prompt))
        # Trigger alerting system
        send_alert('Agent validation failed')

asyncio.run(main())
