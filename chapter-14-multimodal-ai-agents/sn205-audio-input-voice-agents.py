# Chapter 14: Multimodal AI Agents
# Section: Audio Input: Voice Agents
# Language: python  |  source.md line 5477
from pydantic_ai import Agent
from pydantic_ai.messages import AudioUrl

voice_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a voice assistant. Respond conversationally and concisely, suitable for speech output.',
)

async def handle_voice_input(audio_url: str):
    result = await voice_agent.run([AudioUrl(url=audio_url)])
    print(f'Agent response: {result.output}')

import asyncio
asyncio.run(handle_voice_input('https://example.com/voice-message.mp3'))
