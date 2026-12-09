# Chapter 12: Real-World Case Studies and Future Directions
# Section: Emerging Patterns and Best Practices
# Language: python  |  source.md line 4629
from pydantic_ai import Agent

support_agent = Agent('openai:gpt-5.6-terra', instructions='Customer support.')
research_agent = Agent('openai:gpt-5.6-terra', instructions='Research specialist.')
summarizer_agent = Agent('openai:gpt-5.6-terra', instructions='Summarization.')

AGENTS = {
    'support': support_agent,
    'research': research_agent,
    'summarization': summarizer_agent,
}

async def route_request(agent_name: str, message: str):
    agent = AGENTS.get(agent_name)
    if not agent:
        raise ValueError(f'Unknown agent: {agent_name}')
    return await agent.run(message, deps=get_deps())
