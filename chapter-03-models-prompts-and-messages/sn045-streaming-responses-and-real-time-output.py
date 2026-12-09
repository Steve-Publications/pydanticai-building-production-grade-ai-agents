# Chapter 3: Models, Prompts and Messages
# Section: Streaming Responses and Real-Time Output
# Language: python  |  source.md line 1005
import asyncio

from pydantic_ai import Agent, AgentStreamEvent, AgentRunResultEvent

agent = Agent('openai:gpt-5.6-terra')

async def main():
    async with agent.run_stream_events('Hello') as events:
        async for event in events:
            # AgentStreamEvent is a union alias, not a class, so test the
            # AgentRunResultEvent first and treat everything else as a stream event
            if isinstance(event, AgentRunResultEvent):
                print(f'Final result: {event.result.output}')
            else:
                print(f'Stream event: {type(event).__name__}')

asyncio.run(main())
