# Chapter 7: Workflows and Multi-Agent Systems
# Section: Orchestrator vs. Handoff Architectures
# Language: python  |  source.md line 2452
import asyncio

from pydantic_ai import Agent

agent_a = Agent('openai:gpt-5.6-terra', instructions='Triage incoming requests.')
agent_b = Agent('openai:gpt-5.6-terra', instructions='Handle billing questions.')
agent_c = Agent('openai:gpt-5.6-terra', instructions='Handle refund requests.')

def should_handoff_to_b(output: str) -> bool:
    return 'billing' in output.lower()

def should_handoff_to_c(output: str) -> bool:
    return 'refund' in output.lower()

async def handoff_workflow(user_input: str):
    result_a = await agent_a.run(user_input)
    if should_handoff_to_b(result_a.output):
        result_b = await agent_b.run(result_a.output)
        if should_handoff_to_c(result_b.output):
            result_c = await agent_c.run(result_b.output)
            return result_c.output
    return result_a.output

output = asyncio.run(handoff_workflow('I need a refund for my last order'))
print(output)
