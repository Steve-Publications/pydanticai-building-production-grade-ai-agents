# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Production Deployment Architectures
# Language: python  |  source.md line 4016
# lambda_handler.py
import asyncio
from dataclasses import dataclass

from pydantic_ai import Agent

@dataclass
class AppDeps:
    api_key: str

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)  # module-level singleton

def handler(event, context):
    message = event['body']
    deps = AppDeps(api_key='secret')
    result = asyncio.run(agent.run(message, deps=deps))
    return {
        'statusCode': 200,
        'body': result.output,
    }
