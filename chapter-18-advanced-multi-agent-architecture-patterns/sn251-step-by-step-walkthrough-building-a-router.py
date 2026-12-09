# Chapter 18: Advanced Multi-Agent Architecture Patterns
# Section: Step-by-Step Walkthrough: Building a Router
# Language: python  |  source.md line 7166
import asyncio

AGENTS = {
    'billing': billing_agent,
    'technical': technical_agent,
    'sales': sales_agent,
    'general': general_agent,
}

async def handle_request(user_input: str, user_deps: RouterDeps | None = None):
    # Step 1: Route
    routing_result = await router.run(user_input)
    decision = routing_result.output

    # Step 2: Select the appropriate agent
    agent = AGENTS.get(decision.agent, general_agent)

    # Step 3: Run the specialist agent (specialists share RouterDeps)
    deps = user_deps or RouterDeps(user_id='anonymous')
    result = await agent.run(user_input, deps=deps)
    return result.output

print(asyncio.run(handle_request('I was charged twice for my subscription!')))
