# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Alerting and Incident Response
# Language: python  |  source.md line 4150
import logfire
from dataclasses import dataclass

from pydantic_ai import RunContext

@dataclass
class CostTracker:
    total_cost: float = 0.0
    max_daily_cost: float = 100.0

def track_cost(ctx: RunContext[object], result):
    cost = result.usage.input_tokens * 0.0000025 + \
           result.usage.output_tokens * 0.00001
    ctx.deps.total_cost += cost
    if ctx.deps.total_cost > ctx.deps.max_daily_cost:
        logfire.critical('Cost threshold exceeded')
