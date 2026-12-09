# Chapter 17: Agent Memory and Long-Term State
# Section: Step-by-Step Walkthrough: Semantic Memory with Hindsight
# Language: python  |  source.md line 6965
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

@dataclass
class MemoryDeps:
    store: SemanticMemoryStore

memory_agent = Agent(
    'openai:gpt-5.6-terra',
    instructions=(
        'You are a personal assistant who remembers important things about your user. '
        'Before answering questions about the user or their preferences, call '
        'recall_memories with a query describing what you need to know.'
    ),
    deps_type=MemoryDeps,
)

@memory_agent.tool
async def recall_memories(ctx: RunContext[MemoryDeps], query: str) -> str:
    """Retrieve relevant remembered facts about the user.

    Args:
        query: What you want to remember, e.g. 'dietary preferences'
    """
    facts = await ctx.deps.store.query(query, top_k=5)
    if not facts:
        return 'No relevant memories found.'
    return '\n'.join(f'- {fact}' for fact in facts)

async def extract_and_store_memories(conversation_messages):
    """After a conversation, extract and store new memories."""
    result = await extractor.run(str(conversation_messages))
    for memory in result.output.memories:
        if memory.confidence > 0.7:
            await memory_store.add_memory(memory.fact, memory.category)
