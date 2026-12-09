# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: The Hierarchical Pattern
# Language: python  |  source.md line 7365
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

@dataclass
class HierarchyDeps:
    """Shared dependencies handed down the hierarchy."""
    api_key: str

searcher = Agent('openai:gpt-5.6-luna', instructions='You search for information.')
writer = Agent('openai:gpt-5.6-luna', instructions='You write clear reports.')

# Research supervisor manages its own team
research_supervisor = Agent(
    'openai:gpt-5.6-terra',
    deps_type=HierarchyDeps,
    instructions='You lead the research team.',
)

@research_supervisor.tool
async def delegate_search(ctx: RunContext[HierarchyDeps], topic: str) -> str:
    """Ask the searcher to gather material."""
    return await (await searcher.run(topic, usage=ctx.usage)).output

# Writing supervisor manages its own team
writing_supervisor = Agent(
    'openai:gpt-5.6-terra',
    deps_type=HierarchyDeps,
    instructions='You lead the writing team.',
)

@writing_supervisor.tool
async def delegate_write(ctx: RunContext[HierarchyDeps], brief: str) -> str:
    """Ask the writer to draft the report."""
    return await (await writer.run(brief, usage=ctx.usage)).output

# Top-level supervisor coordinates sub-supervisors
top_supervisor = Agent(
    'anthropic:claude-sonnet-5',
    deps_type=HierarchyDeps,
    instructions='Coordinate research and writing teams to produce comprehensive reports.',
)

@top_supervisor.tool
async def delegate_research(ctx: RunContext[HierarchyDeps], topic: str) -> str:
    """Ask the research team to investigate a topic."""
    result = await research_supervisor.run(topic, deps=ctx.deps, usage=ctx.usage)
    return result.output

@top_supervisor.tool
async def delegate_writing(ctx: RunContext[HierarchyDeps], outline: str, research: str) -> str:
    """Ask the writing team to produce a report."""
    result = await writing_supervisor.run(
        f'Write a report following this outline, using this research:\n\nOutline:\n{outline}\n\nResearch:\n{research}',
        deps=ctx.deps,
        usage=ctx.usage,
    )
    return result.output
