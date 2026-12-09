# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: CI/CD Pipelines for AI Applications
# Language: python  |  source.md line 4268
import random

import logfire

async def handle_request(user_id: str, message: str):
    # 10% of traffic goes to the new model
    variant = 'new' if random.random() < 0.1 else 'stable'
    chosen = new_agent if variant == 'new' else stable_agent

    result = await chosen.run(message, deps=deps)
    logfire.info('Request handled', agent=variant)
    return result.output
