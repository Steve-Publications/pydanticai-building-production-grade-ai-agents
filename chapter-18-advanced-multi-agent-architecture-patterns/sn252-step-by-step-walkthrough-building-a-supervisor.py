# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: Step-by-Step Walkthrough: Building a Supervisor
# Language: python  |  source.md line 7205
from dataclasses import dataclass
from pydantic_ai import Agent, RunContext

@dataclass
class SupervisorDeps:
    workers: dict[str, Agent]
    max_iterations: int = 5

# Worker agents
coder = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are an expert Python developer. Write production-quality code.',
)

reviewer = Agent(
    'anthropic:claude-sonnet-5',
    instructions='You are a senior code reviewer. Provide constructive feedback on code quality, correctness and security.',
)

tester = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a QA engineer. Write comprehensive tests and verify code correctness.',
)

# The supervisor delegates to workers via tools
supervisor = Agent(
    'anthropic:claude-sonnet-5',
    deps_type=SupervisorDeps,
    instructions=(
        'You are the project lead. Coordinate the work of your team '
        'to complete coding tasks. Delegate specific work items to '
        'the appropriate team member. Review their output and '
        'request revisions when necessary. Do not write code yourself; '
        'always delegate to the coder.'
    ),
)

@supervisor.tool
async def delegate_to_coder(ctx: RunContext[SupervisorDeps], task: str) -> str:
    """Ask the coder to write or modify code."""
    result = await coder.run(task, usage=ctx.usage)
    return result.output

@supervisor.tool
async def delegate_to_reviewer(ctx: RunContext[SupervisorDeps], code: str) -> str:
    """Ask the reviewer to review code and provide feedback."""
    result = await reviewer.run(f'Review this code:\n\n{code}', usage=ctx.usage)
    return result.output

@supervisor.tool
async def delegate_to_tester(ctx: RunContext[SupervisorDeps], code: str) -> str:
    """Ask the tester to write tests and verify the code."""
    result = await tester.run(f'Write and run tests for this code:\n\n{code}', usage=ctx.usage)
    return result.output
