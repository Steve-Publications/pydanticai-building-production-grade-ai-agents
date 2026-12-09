# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6470
import asyncio

from pydantic_ai.realtime import RealtimeModelSettings

async def main():
    async with agent.realtime(
        'openai:gpt-realtime',
        model_settings=RealtimeModelSettings(
            turn_detection=False,  # Push-to-talk mode
        ),
    ).session() as session:
        print('Push-to-talk session active')
        await asyncio.Event().wait()

asyncio.run(main())
