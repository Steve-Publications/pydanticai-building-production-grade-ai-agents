# Chapter 7: Workflows and Multi-Agent Systems
# Section: State Management Across Agents
# Language: python  |  source.md line 2510
import asyncio
from dataclasses import dataclass, field

from pydantic_ai import Agent

@dataclass
class ConversationState:
    user_preferences: dict = field(default_factory=dict)
    accumulated_results: list = field(default_factory=list)

agent_a = Agent('openai:gpt-5.6-terra', deps_type=ConversationState)
agent_b = Agent('anthropic:claude-sonnet-5', deps_type=ConversationState)

async def main():
    state = ConversationState()
    result_a = await agent_a.run('Hello', deps=state)
    state.accumulated_results.append(result_a.output)
    result_b = await agent_b.run('Summarize', deps=state)
    print(result_b.output)

asyncio.run(main())
