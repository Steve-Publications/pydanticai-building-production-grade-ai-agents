# Chapter 2: Foundations of PydanticAI
# Section: Adding Structure: Instructions and System Prompts
# Language: python  |  source.md line 302
from pydantic_ai import Agent, RunContext

agent = Agent('openai:gpt-5.6-terra', deps_type=str)

@agent.instructions
def get_dynamic_instructions(ctx: RunContext[str]) -> str:
    return f'You are a {ctx.deps} assistant. Be concise and practical.'

result = agent.run_sync('How do I optimize database queries?', deps='database')
# Agent responds as a database expert

result2 = agent.run_sync('Explain CSS grid layout.', deps='web development')
# Agent responds as a web development expert
