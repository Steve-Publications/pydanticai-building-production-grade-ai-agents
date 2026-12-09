# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Architectural Patterns for Complex Applications
# Language: python  |  source.md line 2166
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

researcher_agent = Agent(
    'anthropic:claude-sonnet-5',
    instructions='You are a research specialist.',
    deps_type=AppDeps,
)

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)

@agent.tool
async def delegate_to_researcher(ctx: RunContext[AppDeps], query: str) -> str:
    """Delegate a research task to the specialist agent."""
    result = await researcher_agent.run(query, deps=ctx.deps, usage=ctx.usage)
    return result.output
