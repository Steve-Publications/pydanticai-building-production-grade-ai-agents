# Chapter 2: Foundations of PydanticAI
# Section: Your First Agent: A Complete Walkthrough
# Language: python  |  source.md line 196
from pydantic_ai import Agent

# Create an agent with a specific model
agent = Agent('openai:gpt-5.6-terra')

# Run it synchronously (convenient for scripts and REPL)
result = agent.run_sync('What is the capital of France?')
print(result.output)
# Output: The capital of France is Paris.

# Run it asynchronously (preferred in production applications)
# Note: an agent's model client binds to the event loop of its first model
# call, so the async demo below uses a fresh agent.
import asyncio
async_agent = Agent('openai:gpt-5.6-terra')

async def main():
    result = await async_agent.run('What is the capital of Italy?')
    print(result.output)
    # Output: The capital of Italy is Rome.

asyncio.run(main())
