# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6492
import asyncio

from pydantic_ai.messages import SpeechPart
from pydantic_ai.realtime import TranscriptUpdate

async def handle_voice_call():
    async with agent.realtime('openai:gpt-realtime').session() as session:
        # Monitor transcripts for user speech and agent responses
        async for transcript in session.stream_transcripts():
            if isinstance(transcript, SpeechPart):
                if transcript.speaker == 'user':
                    print(f'User said: {transcript.transcript}')
                else:
                    print(f'Agent: {transcript.transcript}')
            else:
                # TranscriptUpdate - incremental updates
                print(f'Update: {transcript}')

asyncio.run(handle_voice_call())
