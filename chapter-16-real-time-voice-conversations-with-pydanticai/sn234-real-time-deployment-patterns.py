# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Real-Time Deployment Patterns
# Language: python  |  source.md line 6550
from fastapi import FastAPI
from pydantic_ai import Agent
import logfire

app = FastAPI()
logfire.configure()
logfire.instrument_pydantic_ai()

agent = Agent(
    instructions='You are a friendly voice assistant.',
)

@app.post('/api/realtime/signaling')
async def realtime_signaling(sdp_offer: str):
    """Answer a WebRTC SDP offer from the client browser."""
    # answer_webrtc_offer resolves the agent's realtime config
    # and returns the SDP answer for the browser
    answer = agent.realtime('openai:gpt-realtime').answer_webrtc_offer(sdp_offer)
    return {
        'sdp': answer.sdp,
        'session_id': answer.session.session_id,
        'provider': answer.session.provider_name,
    }
