# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Shared Dependencies Across Agents
# Language: python  |  source.md line 2128
import asyncio

agent_a = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)
agent_b = Agent('anthropic:claude-sonnet-5', deps_type=AppDeps)

# Same deps object works for both (reusing the deps created at startup above)
async def main():
    result_a = await agent_a.run('Query A', deps=deps)
    result_b = await agent_b.run('Query B', deps=deps)

asyncio.run(main())
