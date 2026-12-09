# Chapter 6: Agents, Dependencies and Dependency Injection
# Section: Custom Dependency Providers
# Language: python  |  source.md line 2108
from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    deps = AppDeps(
        api=APIClient(base_url='https://api.example.com'),
        db=DatabaseConn(connection_string='postgresql://...', api_key='secret'),
    )
    yield deps
    await deps.api.close()

app = FastAPI(lifespan=lifespan)
