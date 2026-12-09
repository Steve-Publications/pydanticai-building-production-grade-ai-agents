# Chapter 17: Agent Memory and Long-Term State
# Section: Using StepPersistence for Less Boilerplate
# Language: python  |  source.md line 6844
import asyncio
from pydantic_ai import Agent
from pydantic_ai_harness import StepPersistence
from pydantic_ai_harness.step_persistence import SqliteStepStore

# Configure SQLite persistence
store = SqliteStepStore(database='runs.db')
persistence = StepPersistence(store=store, agent_name='my_agent')

# Add as a capability
agent_with_memory = Agent(
    'openai:gpt-5.6-terra',
    instructions='You are a helpful assistant with memory of past conversations.',
    capabilities=[persistence],
)

async def main():
    result = await agent_with_memory.run(
        'What did we discuss last time?',
        conversation_id='user-123-session-456',
    )
    print(result.output)

asyncio.run(main())
