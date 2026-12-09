# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Step-by-Step Walkthrough: Building a Production Voice Agent
# Language: python  |  source.md line 6442
import asyncio

from pydantic_ai.realtime import RealtimeModelSettings, TurnDetection

# Turn detection configured at session time
async def main():
    async with agent.realtime(
        'openai:gpt-realtime',
        model_settings=RealtimeModelSettings(
            # Automatically detect when the user stops speaking
            turn_detection=TurnDetection(
                sensitivity='high',      # Sensitivity level: low/medium/high
                prefix_padding_ms=300,   # Keep audio before speech starts
                silence_duration_ms=400, # Wait this long after speech stops
            ),
            # Allow the model to use tools during conversation
            tool_choice='auto',
        ),
    ).session() as session:
        print('Voice session with turn detection active')
        await asyncio.Event().wait()

asyncio.run(main())
