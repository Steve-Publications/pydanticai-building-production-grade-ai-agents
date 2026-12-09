# Chapter 7: Workflows and Multi-Agent Systems
# Section: State Management Across Agents
# Language: python  |  source.md line 2484
import asyncio

from pydantic_ai import Agent

agent_a = Agent('openai:gpt-5.6-terra', instructions='Answer the user question.')
agent_b = Agent('openai:gpt-5.6-terra', instructions='Continue the conversation.')

async def main():
    user_input = 'Explain how retry logic works'

    # Agent A produces output
    result_a = await agent_a.run(user_input)

    # Agent B continues the same conversation
    result_b = await agent_b.run(
        'Follow up on this',
        message_history=result_a.all_messages(),
    )
    print(result_b.output)

asyncio.run(main())
