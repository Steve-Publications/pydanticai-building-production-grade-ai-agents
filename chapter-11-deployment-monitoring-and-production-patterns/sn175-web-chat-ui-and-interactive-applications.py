# Chapter 11: Deployment, Monitoring and Production Patterns
# Section: Web Chat UI and Interactive Applications
# Language: python  |  source.md line 4314
from pydantic_ai import Agent

agent = Agent('openai:gpt-5.6-terra', system_prompt='You are a helpful assistant.')

app = agent.to_web()
# Run with: uvicorn app:app --reload
