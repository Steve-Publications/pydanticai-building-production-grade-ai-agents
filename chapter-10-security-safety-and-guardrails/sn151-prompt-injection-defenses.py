# Chapter 10: Security, Safety and Guardrails
# Section: Prompt Injection Defenses
# Language: python  |  source.md line 3674
from pydantic_ai import Agent

extractor = Agent('openai:gpt-5.6-luna', instructions='Extract the user\'s intent.')
executor = Agent('anthropic:claude-sonnet-5', instructions='Execute the extracted instruction safely.')

async def safe_execute(user_input: str):
    intent_result = await extractor.run(f'Intent: {user_input}')
    # Additional validation of extracted intent...
    return await executor.run(intent_result.output)
