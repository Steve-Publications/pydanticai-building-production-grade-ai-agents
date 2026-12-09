# Chapter 9: Performance Optimization and Scaling
# Section: Scaling Patterns
# Language: python  |  source.md line 3493
from dataclasses import dataclass

from fastapi import FastAPI
from pydantic import BaseModel

from pydantic_ai import Agent

app = FastAPI()

@dataclass
class AppDeps:
    api_key: str

class ChatRequest(BaseModel):
    message: str

def get_deps() -> AppDeps:
    return AppDeps(api_key='secret')

# Each instance creates agents once at startup
agent = Agent('openai:gpt-5.6-terra', deps_type=AppDeps)

@app.post('/chat')
async def chat(request: ChatRequest):
    result = await agent.run(request.message, deps=get_deps())
    return {'response': result.output}
