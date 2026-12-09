# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6520
import asyncio

def play(chunk: bytes) -> None:
    ...  # write to your audio output device

async def main():
    async with agent.realtime('openai:gpt-realtime').session(handle_barge_in=True) as session:
        async for chunk in session.stream_audio():
            play(chunk)  # one device-paced view, so playback position is known

asyncio.run(main())
