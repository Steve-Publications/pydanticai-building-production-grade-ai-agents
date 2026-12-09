# Chapter 2: Foundations of PydanticAI
# Section: The Core Abstractions: Models, Messages and Agents
# Language: python  |  source.md line 178
from pydantic_ai import Agent

# Different providers via string specification
agent_openai = Agent('openai:gpt-5.6-terra')
agent_anthropic = Agent('anthropic:claude-sonnet-5')
agent_google = Agent('google:gemini-3.8-flash')
agent_groq = Agent('groq:llama-3.3-70b-versatile')
