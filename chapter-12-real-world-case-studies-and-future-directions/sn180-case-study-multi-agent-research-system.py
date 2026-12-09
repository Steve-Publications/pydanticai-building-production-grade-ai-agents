# Chapter 12: Real-World Case Studies and Future Directions
# Section: Case Study: Multi-Agent Research System
# Language: python  |  source.md line 4507
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

# Define the dependency class used by the research orchestrator
@dataclass
class ResearchDeps:
    """Dependencies injected into the multi-agent research system."""
    api_key: str  # API key for external services
    max_iterations: int = 3  # Maximum number of research iterations

researcher_agent = Agent(
    'anthropic:claude-sonnet-5',
    instructions='You are a research specialist.',
    deps_type=ResearchDeps,
)

analyst_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are an analysis specialist.',
    deps_type=ResearchDeps,
)

orchestrator = Agent(
    'openai:gpt-5.6-terra',
    deps_type=ResearchDeps,
)

@orchestrator.tool
async def delegate_search(ctx: RunContext[ResearchDeps], query: str) -> list[dict]:
    """Delegate a web search to the research agent."""
    result = await researcher_agent.run(query, deps=ctx.deps, usage=ctx.usage)
    return result.output

@orchestrator.tool
async def delegate_analysis(ctx: RunContext[ResearchDeps], findings: list[dict]) -> dict:
    """Delegate analysis to the analysis agent."""
    result = await analyst_agent.run(str(findings), deps=ctx.deps, usage=ctx.usage)
    return result.output
