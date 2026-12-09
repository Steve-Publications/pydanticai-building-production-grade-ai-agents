# Chapter 3: Models, Prompts and Messages
# Section: The Message Protocol: System, User and Assistant Messages
# Language: python  |  source.md line 812
import asyncio

from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra')

async def main():
    previous_result = await agent.run('What is the capital of Japan?')

    # Continue a previous conversation
    result = await agent.run(
        'What about Paris?',
        message_history=previous_result.all_messages(),
    )
    print(result.output)

asyncio.run(main())
