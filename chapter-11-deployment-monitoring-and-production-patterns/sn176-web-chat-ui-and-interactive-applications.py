# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Web Chat UI and Interactive Applications
# Language: python  |  source.md line 4325
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from pydantic_ai import Agent

app = FastAPI()
agent = Agent('openai:gpt-5.6-terra')

class ChatRequest(BaseModel):
    message: str

@app.post('/chat/stream')
async def chat_stream(request: ChatRequest):
    async def stream():
        async with agent.run_stream(request.message) as response:
            async for text in response.stream_text(delta=True):
                yield f'data: {text}\n\n'
    return StreamingResponse(stream(), media_type='text/event-stream')
