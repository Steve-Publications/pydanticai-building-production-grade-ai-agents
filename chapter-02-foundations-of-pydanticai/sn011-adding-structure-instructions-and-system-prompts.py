# Chapter 2: Foundations of PydanticAI
# Section: Adding Structure: Instructions and System Prompts
# Language: python  |  source.md line 287
from pydantic_ai import Agent

agent = Agent(
    'openai:gpt-5.6-terra',
    instructions=[
        'You are a technical writing assistant.',
        'Always use clear, simple language.',
        'Include code examples when explaining programming concepts.',
    ],
)
