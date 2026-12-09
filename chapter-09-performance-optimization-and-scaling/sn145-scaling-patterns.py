# Chapter 9: Performance Optimization and Scaling
# Section: Scaling Patterns
# Language: python  |  source.md line 3546
from fastapi.responses import StreamingResponse

@app.post('/chat/stream')
async def chat_stream(request: ChatRequest):
    async def stream():
        async with agent.run_stream(request.message) as response:
            async for text in response.stream_text(delta=True):
                yield text
    return StreamingResponse(stream(), media_type='text/plain')
