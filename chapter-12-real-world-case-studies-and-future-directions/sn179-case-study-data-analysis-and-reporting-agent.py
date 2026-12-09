# Chapter 12: Real-World Case Studies and Future Directions
# Section: Case Study: Data Analysis and Reporting Agent
# Language: python  |  source.md line 4455
from dataclasses import dataclass
from typing import List, Literal

from pydantic import BaseModel
from pydantic_ai import Agent, RunContext

class MarketInsight(BaseModel):
    asset: str
    trend: Literal['up', 'down', 'neutral']
    confidence: float
    key_factors: List[str]

# Define the dependency class used by the market analysis agent
@dataclass
class MarketDeps:
    """Dependencies injected into the market analysis agent."""
    api: object  # Market data API client for fetching historical prices

analysis_agent = Agent(
    'anthropic:claude-sonnet-5',
    output_type=MarketInsight,
    deps_type=MarketDeps,
)

@analysis_agent.tool
def fetch_market_data(ctx: RunContext[MarketDeps], asset: str) -> dict:
    """Fetch market data for an asset."""
    return ctx.deps.api.get_historical_prices(asset, days=30)

@analysis_agent.tool
def calculate_metrics(ctx: RunContext[MarketDeps], data: dict) -> dict:
    """Calculate key financial metrics."""
    prices = [p['close'] for p in data['prices']]
    return {
        'average': sum(prices) / len(prices),
        'volatility': (sum((p - sum(prices)/len(prices))**2 for p in prices) / len(prices)) ** 0.5,
    }
