# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Production Deployment Architectures
# Language: python  |  source.md line 3963
# app.py
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass

from fastapi import FastAPI
from pydantic import BaseModel
from pydantic_ai import Agent

@dataclass
class AppDeps:
    api_key: str

agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)

# In production, manage the agent's HTTP clients explicitly: entering the
# agent once at startup shares one provider client per model across all runs
# and closes it on shutdown. Without this, each run creates (and never
# closes) its own client when the model is given as a string.
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    async with agent:
        yield

app = FastAPI(lifespan=lifespan)

class ChatRequest(BaseModel):
    message: str

def get_deps() -> AppDeps:
    return AppDeps(api_key='secret')

@app.post('/chat')
async def chat(request: ChatRequest):
    deps = get_deps()
    result = await agent.run(request.message, deps=deps)
    return {'response': result.output}
